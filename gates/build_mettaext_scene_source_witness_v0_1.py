#!/usr/bin/env python3
"""Build an evidence-only Mettaext scene source-witness fragment."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path
from typing import Any


CONTRACT = "mettaext.scene_source_witness.v0.1"
EXTRACTOR_ID = "unicode-capitalized-surface-occurrence"
EXTRACTOR_VERSION = "0.1.0"
_TOKEN_RE = re.compile(r"(?<!\w)[^\W\d_][\w’']*(?!\w)", re.UNICODE)


class WitnessBuildError(ValueError):
    """Raised when source witnessing cannot remain inside its contract."""


def _read_source_beneath_root(
    source_path: Path | str, source_root: Path | str
) -> tuple[bytes, str]:
    """Read one regular file by a no-follow descriptor walk from an opened root."""
    try:
        source_absolute = os.path.abspath(os.fspath(source_path))
        root_absolute = os.path.abspath(os.fspath(source_root))
        relative = os.path.relpath(source_absolute, root_absolute)
        parts = Path(relative).parts
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessBuildError("source file is outside declared source root") from exc
    if not parts or relative == "." or any(part in {"", ".", ".."} for part in parts):
        raise WitnessBuildError("source file is outside declared source root")

    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    file_flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
    opened: list[int] = []
    try:
        current_fd = os.open(root_absolute, directory_flags)
        opened.append(current_fd)
        for component in parts[:-1]:
            current_fd = os.open(component, directory_flags, dir_fd=current_fd)
            opened.append(current_fd)
        source_fd = os.open(parts[-1], file_flags, dir_fd=current_fd)
        opened.append(source_fd)
        if not stat.S_ISREG(os.fstat(source_fd).st_mode):
            raise WitnessBuildError("source path is not a regular file")
        chunks: list[bytes] = []
        while True:
            chunk = os.read(source_fd, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks), Path(*parts).as_posix()
    except WitnessBuildError:
        raise
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessBuildError(f"cannot read source beneath declared source root: {exc}") from exc
    finally:
        primary_active = sys.exc_info()[0] is not None
        close_error: OSError | None = None
        for fd in reversed(opened):
            try:
                os.close(fd)
            except OSError as exc:
                if close_error is None:
                    close_error = exc
        if close_error is not None and not primary_active:
            raise WitnessBuildError(f"cannot close source descriptor: {close_error}") from close_error


def _witness_id(source_sha256: str, byte_start: int, byte_end: int, surface: str) -> str:
    material = f"{source_sha256}\0{byte_start}\0{byte_end}\0{surface}".encode("utf-8")
    digest = hashlib.sha256(material).hexdigest()[:24]
    return f"witness.surface_candidate.{digest}"


def _char_to_byte_offsets(text: str) -> list[int]:
    offsets = [0]
    total = 0
    for character in text:
        total += len(character.encode("utf-8"))
        offsets.append(total)
    return offsets


def _line_columns(text: str, char_start: int, char_end: int) -> tuple[int, int, int]:
    line_start = text.rfind("\n", 0, char_start) + 1
    line = text.count("\n", 0, char_start) + 1
    column_start = char_start - line_start + 1
    column_end = char_end - line_start + 1
    return line, column_start, column_end


def build_fragment(source_path: Path | str, source_root: Path | str) -> dict[str, Any]:
    raw, relative_path = _read_source_beneath_root(source_path, source_root)
    if not raw:
        raise WitnessBuildError("source file is empty")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise WitnessBuildError("source file is not valid UTF-8") from exc

    source_sha256 = hashlib.sha256(raw).hexdigest()
    char_to_byte = _char_to_byte_offsets(text)
    witnesses: list[dict[str, Any]] = []

    for match in _TOKEN_RE.finditer(text):
        surface = match.group(0)
        if not surface[0].isupper():
            continue
        char_start, char_end = match.span()
        byte_start = char_to_byte[char_start]
        byte_end = char_to_byte[char_end]
        line, column_start, column_end = _line_columns(text, char_start, char_end)
        witnesses.append(
            {
                "witness_id": _witness_id(source_sha256, byte_start, byte_end, surface),
                "kind": "surface_candidate",
                "surface": surface,
                "source_span": {
                    "byte_start": byte_start,
                    "byte_end": byte_end,
                    "char_start": char_start,
                    "char_end": char_end,
                    "line": line,
                    "column_start": column_start,
                    "column_end": column_end,
                },
            }
        )

    if not witnesses:
        raise WitnessBuildError("source produced no witnessable surface candidates")

    return {
        "contract": CONTRACT,
        "authority": "structured_witness",
        "promotion_state": "evidence_only",
        "source": {
            "vault_relative_path": relative_path,
            "sha256": source_sha256,
            "byte_size": len(raw),
            "character_count": len(text),
            "encoding": "UTF-8",
        },
        "producer": {
            "system": "mettaext",
            "component": "scene_source_witness_builder",
            "extractor_id": EXTRACTOR_ID,
            "extractor_version": EXTRACTOR_VERSION,
        },
        "extraction": {
            "witness_kind": "surface_candidate",
            "ordering": "ascending_byte_start",
            "span_convention": "zero_based_half_open",
            "witness_count": len(witnesses),
        },
        "witnesses": witnesses,
    }


def _serialize_fragment(fragment: dict[str, Any]) -> bytes:
    return (
        json.dumps(fragment, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False)
        + "\n"
    ).encode("utf-8")


def build_fragment_bytes(source_path: Path | str, source_root: Path | str) -> bytes:
    return _serialize_fragment(build_fragment(source_path, source_root))


def _emit_stdout(payload: bytes, stdout_fd: int = 1) -> None:
    """Check and emit through one duplicate, never resolving fd 1 a second time."""
    duplicate: int | None = None
    body_error: OSError | None = None
    try:
        duplicate = os.dup(stdout_fd)
        if not stat.S_ISFIFO(os.fstat(duplicate).st_mode):
            raise WitnessBuildError(
                "stdout must be a FIFO/pipe; refusing all other descriptor kinds"
            )
        view = memoryview(payload)
        while view:
            written = os.write(duplicate, view)
            if written <= 0:
                raise OSError("stdout write made no progress")
            view = view[written:]
    except WitnessBuildError:
        raise
    except OSError as exc:
        body_error = exc
        raise WitnessBuildError(f"cannot emit witness to stdout: {exc}") from exc
    finally:
        if duplicate is not None:
            try:
                os.close(duplicate)
            except OSError as exc:
                if body_error is None and sys.exc_info()[0] is None:
                    raise WitnessBuildError(f"cannot close duplicated stdout: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Pinned UTF-8 scene-source file")
    parser.add_argument("--source-root", required=True, help="Source-vault containment root")
    args = parser.parse_args()

    _emit_stdout(build_fragment_bytes(args.source, args.source_root), sys.stdout.fileno())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
