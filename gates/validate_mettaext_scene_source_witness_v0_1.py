#!/usr/bin/env python3
"""Independently validate mettaext.scene_source_witness.v0.1."""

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

import jsonschema


FORBIDDEN_AUTHORITY_KEYS = frozenset(
    {
        "presence",
        "accepted",
        "accepted_facts",
        "runtime_admission",
        "runtime_admitted",
        "canon",
        "execution",
        "executed",
        "osp_emitted",
        "rendering",
        "runtime_ready",
        "truth",
        "reality",
        "renderability",
        "acceptance",
        "entity_identity",
    }
)
_EXTRACTOR_TOKEN_RE = re.compile(r"(?<!\w)[^\W\d_][\w’']*(?!\w)", re.UNICODE)
_CANONICAL_SCHEMA = (
    Path(__file__).resolve().parents[1]
    / "contracts"
    / "mettaext-scene-source-witness-v0.1"
    / "mettaext.scene_source_witness.v0.1.schema.json"
)
_CANONICAL_SCHEMA_SHA256 = "0b18b8c5dccff4a4daf77459ef3a2c70d8032285dd1b763702603c505acd52d9"
_CONTRACT_CONSTANTS = {
    ("contract",): "mettaext.scene_source_witness.v0.1",
    ("authority",): "structured_witness",
    ("promotion_state",): "evidence_only",
    ("source", "encoding"): "UTF-8",
    ("producer", "system"): "mettaext",
    ("producer", "component"): "scene_source_witness_builder",
    ("producer", "extractor_id"): "unicode-capitalized-surface-occurrence",
    ("producer", "extractor_version"): "0.1.0",
    ("extraction", "witness_kind"): "surface_candidate",
    ("extraction", "ordering"): "ascending_byte_start",
    ("extraction", "span_convention"): "zero_based_half_open",
}


class WitnessValidationError(ValueError):
    """Raised when a witness fragment fails closed."""


def _strict_constant(value: str) -> Any:
    raise WitnessValidationError(f"invalid non-finite JSON number: {value}")


def _strict_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise WitnessValidationError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _parse_json_bytes(raw: bytes, path: Path) -> Any:
    try:
        text = raw.decode("utf-8")
        return json.loads(
            text,
            object_pairs_hook=_strict_pairs,
            parse_constant=_strict_constant,
        )
    except WitnessValidationError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise WitnessValidationError(f"invalid JSON file {path}: {exc}") from exc


def _load_json(path: Path) -> Any:
    try:
        raw = path.read_bytes()
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessValidationError(f"cannot read JSON file {path}: {exc}") from exc
    return _parse_json_bytes(raw, path)


def _reject_external_schema_refs(value: Any) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            if key in {"$ref", "$dynamicRef"} and (
                not isinstance(item, str) or not item.startswith("#")
            ):
                raise WitnessValidationError(f"external schema reference forbidden: {item!r}")
            _reject_external_schema_refs(item)
    elif isinstance(value, list):
        for item in value:
            _reject_external_schema_refs(item)


def _find_forbidden_key(value: Any) -> tuple[str, str] | None:
    stack: list[tuple[Any, str, int]] = [(value, "$", 0)]
    while stack:
        current, path, depth = stack.pop()
        if depth > 128:
            raise WitnessValidationError("JSON nesting exceeds maximum validation depth")
        if isinstance(current, dict):
            children: list[tuple[Any, str, int]] = []
            for key, item in current.items():
                child = f"{path}.{key}"
                if key in FORBIDDEN_AUTHORITY_KEYS:
                    return child, key
                children.append((item, child, depth + 1))
            stack.extend(reversed(children))
        elif isinstance(current, list):
            stack.extend(
                (item, f"{path}[{index}]", depth + 1)
                for index, item in reversed(list(enumerate(current)))
            )
    return None


def _enforce_contract_constants(fragment: dict[str, Any]) -> None:
    for path, expected in _CONTRACT_CONSTANTS.items():
        current: Any = fragment
        try:
            for key in path:
                current = current[key]
        except (KeyError, TypeError):
            raise WitnessValidationError(
                f"contract constant {'.'.join(path)} is missing"
            ) from None
        if current != expected:
            raise WitnessValidationError(
                f"contract constant {'.'.join(path)} must be {expected!r}"
            )


def _read_source_beneath_root(
    source_path: Path | str, source_root: Path | str
) -> tuple[bytes, str]:
    try:
        source_absolute = os.path.abspath(os.fspath(source_path))
        root_absolute = os.path.abspath(os.fspath(source_root))
        relative = os.path.relpath(source_absolute, root_absolute)
        parts = Path(relative).parts
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessValidationError("source path is not a file inside declared source root") from exc
    if not parts or relative == "." or any(part in {"", ".", ".."} for part in parts):
        raise WitnessValidationError("source path is not a file inside declared source root")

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
            raise WitnessValidationError("source path is not a regular file")
        chunks: list[bytes] = []
        while True:
            chunk = os.read(source_fd, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks), Path(*parts).as_posix()
    except WitnessValidationError:
        raise
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessValidationError(
            f"cannot read source beneath declared source root: {exc}"
        ) from exc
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
            raise WitnessValidationError(
                f"cannot close source descriptor: {close_error}"
            ) from close_error


def _expected_witness_id(
    source_sha256: str, byte_start: int, byte_end: int, surface: str
) -> str:
    material = f"{source_sha256}\0{byte_start}\0{byte_end}\0{surface}".encode("utf-8")
    digest = hashlib.sha256(material).hexdigest()[:24]
    return f"witness.surface_candidate.{digest}"


def _expected_line_columns(text: str, char_start: int, char_end: int) -> tuple[int, int, int]:
    line_start = text.rfind("\n", 0, char_start) + 1
    return (
        text.count("\n", 0, char_start) + 1,
        char_start - line_start + 1,
        char_end - line_start + 1,
    )


def _char_to_byte_offsets(text: str) -> list[int]:
    offsets = [0]
    total = 0
    for character in text:
        total += len(character.encode("utf-8"))
        offsets.append(total)
    return offsets


def _expected_extractor_witnesses(text: str, source_sha256: str) -> list[dict[str, Any]]:
    char_to_byte = _char_to_byte_offsets(text)
    expected: list[dict[str, Any]] = []
    for match in _EXTRACTOR_TOKEN_RE.finditer(text):
        surface = match.group(0)
        if not surface[0].isupper():
            continue
        char_start, char_end = match.span()
        byte_start = char_to_byte[char_start]
        byte_end = char_to_byte[char_end]
        line, column_start, column_end = _expected_line_columns(text, char_start, char_end)
        expected.append(
            {
                "witness_id": _expected_witness_id(
                    source_sha256, byte_start, byte_end, surface
                ),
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
    return expected


def validate_fragment(
    *, fragment_path: Path | str, source_path: Path | str, source_root: Path | str, schema_path: Path | str
) -> dict[str, Any]:
    try:
        fragment_file = Path(fragment_path)
        schema_file = Path(schema_path)
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessValidationError(f"invalid validation path input: {exc}") from exc

    try:
        raw_fragment = fragment_file.read_bytes()
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessValidationError(f"cannot read JSON file {fragment_file}: {exc}") from exc
    fragment = _parse_json_bytes(raw_fragment, fragment_file)
    if not isinstance(fragment, dict):
        raise WitnessValidationError("schema validation failed: fragment root must be an object")

    forbidden = _find_forbidden_key(fragment)
    if forbidden:
        path, key = forbidden
        raise WitnessValidationError(f"forbidden authority claim {key!r} at {path}")
    if fragment.get("promotion_state") != "evidence_only":
        raise WitnessValidationError("forbidden authority claim: promotion_state must remain evidence_only")

    if Path(os.path.abspath(schema_file)) != _CANONICAL_SCHEMA:
        raise WitnessValidationError("schema path is not the contract's canonical schema")
    try:
        raw_schema = schema_file.read_bytes()
    except (TypeError, ValueError, OSError) as exc:
        raise WitnessValidationError(f"cannot read JSON file {schema_file}: {exc}") from exc
    if hashlib.sha256(raw_schema).hexdigest() != _CANONICAL_SCHEMA_SHA256:
        raise WitnessValidationError("canonical schema identity SHA-256 mismatch")
    schema = _parse_json_bytes(raw_schema, schema_file)
    _reject_external_schema_refs(schema)
    try:
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema).validate(fragment)
    except jsonschema.exceptions.SchemaError as exc:
        raise WitnessValidationError(f"schema definition invalid: {exc.message}") from exc
    except jsonschema.exceptions.ValidationError as exc:
        instance_path = ".".join(str(part) for part in exc.absolute_path) or "$"
        raise WitnessValidationError(
            f"schema validation failed at {instance_path}: {exc.message}"
        ) from exc

    _enforce_contract_constants(fragment)

    raw, actual_relative = _read_source_beneath_root(source_path, source_root)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise WitnessValidationError("source is not valid UTF-8") from exc

    source_data = fragment["source"]
    if source_data["vault_relative_path"] != actual_relative:
        raise WitnessValidationError("declared source path does not match pinned source")

    source_sha256 = hashlib.sha256(raw).hexdigest()
    if source_data["sha256"] != source_sha256:
        raise WitnessValidationError("source SHA-256 does not match pinned source bytes")
    if source_data["byte_size"] != len(raw) or source_data["character_count"] != len(text):
        raise WitnessValidationError("source size binding does not match pinned source")

    witnesses = fragment["witnesses"]
    if fragment["extraction"]["witness_count"] != len(witnesses):
        raise WitnessValidationError("witness count does not match witness array")

    expected_witnesses = _expected_extractor_witnesses(text, source_sha256)
    if len(witnesses) != len(expected_witnesses):
        raise WitnessValidationError(
            "declared extractor completeness mismatch: witness count differs from source"
        )
    char_to_byte = _char_to_byte_offsets(text)

    seen_ids: set[str] = set()
    previous_end = 0
    for index, witness in enumerate(witnesses):
        witness_id = witness["witness_id"]
        if witness_id in seen_ids:
            raise WitnessValidationError(f"duplicate witness_id: {witness_id}")
        seen_ids.add(witness_id)

        span = witness["source_span"]
        byte_start, byte_end = span["byte_start"], span["byte_end"]
        char_start, char_end = span["char_start"], span["char_end"]
        if byte_start < previous_end:
            raise WitnessValidationError(f"witness spans overlap or are out of order at index {index}")
        if not (0 <= byte_start < byte_end <= len(raw)):
            raise WitnessValidationError(f"byte span out of range at index {index}")
        if not (0 <= char_start < char_end <= len(text)):
            raise WitnessValidationError(f"character span out of range at index {index}")
        if (
            char_to_byte[char_start] != byte_start
            or char_to_byte[char_end] != byte_end
        ):
            raise WitnessValidationError(
                f"byte and character spans do not identify the same source occurrence at index {index}"
            )

        surface = witness["surface"]
        try:
            byte_surface = raw[byte_start:byte_end].decode("utf-8")
        except UnicodeDecodeError as exc:
            raise WitnessValidationError(f"byte span is not a UTF-8 boundary at index {index}") from exc
        char_surface = text[char_start:char_end]
        if byte_surface != surface or char_surface != surface:
            raise WitnessValidationError(f"surface does not match pinned source span at index {index}")

        expected_positions = _expected_line_columns(text, char_start, char_end)
        actual_positions = (span["line"], span["column_start"], span["column_end"])
        if actual_positions != expected_positions:
            raise WitnessValidationError(f"line/column span does not match source at index {index}")

        expected_id = _expected_witness_id(source_sha256, byte_start, byte_end, surface)
        if witness_id != expected_id:
            raise WitnessValidationError(f"witness_id does not bind exact source occurrence at index {index}")
        if witness != expected_witnesses[index]:
            raise WitnessValidationError(
                f"declared extractor output mismatch at witness index {index}"
            )
        previous_end = byte_end

    return {
        "valid": True,
        "contract": fragment["contract"],
        "authority": fragment["authority"],
        "promotion_state": fragment["promotion_state"],
        "source_sha256": source_sha256,
        "fragment_sha256": hashlib.sha256(raw_fragment).hexdigest(),
        "witness_count": len(witnesses),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fragment")
    parser.add_argument("--source", required=True)
    parser.add_argument("--source-root", required=True)
    parser.add_argument("--schema", required=True)
    args = parser.parse_args()

    result = validate_fragment(
        fragment_path=args.fragment,
        source_path=args.source,
        source_root=args.source_root,
        schema_path=args.schema,
    )
    for key, value in result.items():
        print(f"{key.upper()}={value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
