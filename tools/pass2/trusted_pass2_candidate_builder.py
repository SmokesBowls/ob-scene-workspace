#!/usr/bin/env python3
"""Build one deterministic proposal-only Pass 2 candidate fragment."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import stat
import sys
from collections import OrderedDict
from pathlib import Path
from typing import Any


BASELINE_COMMIT = "3bb9b85be7949b299ff12ab67fffe246363a1581"
EXPECTED_RECEIPT_HASH = "901bea232c182d78f79e4af80e3f56f0077808c2d7ecdd58c76ce70928960893"
EXPECTED_RECEIPT_FILE_SHA256 = "46e477869e3849591c5bbf04bae41400c3dcab5974c142e444626c9960e16763"
LOCK_RELATIVE = Path("config/pass2/trusted_ticket1_upstream.lock.json")
RECEIPT_RELATIVE = Path(
    "evidence/mettaext-scene-source-witness-v0.1/ticket-1.validation-receipt.v0.1.json"
)
EXPECTED_PINNED_SOURCE = Path(
    "/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md"
)
OUTPUT_PARENT = Path("candidates/pass2")
AUTHORIZED_OUTPUT = Path(
    "candidates/pass2/scene_01.candidate-fragment.v0.1.json"
)


class CandidateBuildError(ValueError):
    """Raised when deterministic candidate production cannot remain in contract."""


def resolve_repository_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _strict_constant(value: str) -> Any:
    raise CandidateBuildError(f"invalid non-finite JSON number: {value}")


def _strict_float(value: str) -> float:
    parsed = float(value)
    if not math.isfinite(parsed):
        raise CandidateBuildError(f"invalid non-finite JSON number: {value}")
    return parsed


def _strict_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise CandidateBuildError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_strict_json_bytes(path: Path) -> tuple[bytes, Any]:
    try:
        absolute = Path(os.path.abspath(path))
        raw = _read_no_follow_from_root(Path("/"), absolute.parts[1:])
    except CandidateBuildError:
        raise
    except (OSError, TypeError, ValueError) as exc:
        raise CandidateBuildError(f"cannot read trusted JSON file {path}: {exc}") from exc
    try:
        parsed = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_strict_pairs,
            parse_constant=_strict_constant,
            parse_float=_strict_float,
        )
    except CandidateBuildError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise CandidateBuildError(f"invalid trusted JSON file {path}: {exc}") from exc
    return raw, parsed


def _is_plain_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def validate_trusted_lock(lock: Any) -> None:
    expected_keys = {
        "lock_contract",
        "version",
        "upstream_ticket",
        "receipt_contract",
        "reviewed_contract",
        "expected_receipt_hash",
        "expected_receipt_file_sha256",
    }
    if not isinstance(lock, dict) or set(lock) != expected_keys:
        raise CandidateBuildError("trusted lock must have the exact closed key set")
    constants = {
        "lock_contract": "mettaext.pass2_trusted_upstream.v0.1",
        "upstream_ticket": "mettaext-scene-source-witness-v0.1",
        "receipt_contract": "mettaext.ticket_validation_receipt.v0.1",
        "reviewed_contract": "mettaext.scene_source_witness.v0.1",
        "expected_receipt_hash": EXPECTED_RECEIPT_HASH,
        "expected_receipt_file_sha256": EXPECTED_RECEIPT_FILE_SHA256,
    }
    if not _is_plain_int(lock["version"]) or lock["version"] != 1:
        raise CandidateBuildError("trusted lock version must be integer 1")
    for key, expected in constants.items():
        if lock[key] != expected:
            raise CandidateBuildError(f"trusted lock field {key} does not match pinned value")


def _canonical_receipt_bytes(receipt: dict[str, Any]) -> bytes:
    material = dict(receipt)
    if "receipt_hash" not in material:
        raise CandidateBuildError("Ticket 1 receipt is missing receipt_hash")
    material.pop("receipt_hash")
    try:
        return json.dumps(
            material,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, RecursionError) as exc:
        raise CandidateBuildError(f"Ticket 1 receipt cannot be canonicalized: {exc}") from exc


def validate_ticket1_receipt(
    lock: dict[str, Any], receipt_bytes: bytes
) -> dict[str, Any]:
    if hashlib.sha256(receipt_bytes).hexdigest() != lock["expected_receipt_file_sha256"]:
        raise CandidateBuildError("Ticket 1 receipt file SHA-256 mismatch")
    try:
        receipt = json.loads(
            receipt_bytes.decode("utf-8"),
            object_pairs_hook=_strict_pairs,
            parse_constant=_strict_constant,
            parse_float=_strict_float,
        )
    except CandidateBuildError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise CandidateBuildError(f"invalid Ticket 1 receipt JSON: {exc}") from exc
    if not isinstance(receipt, dict):
        raise CandidateBuildError("Ticket 1 receipt root must be an object")
    computed = hashlib.sha256(_canonical_receipt_bytes(receipt)).hexdigest()
    if computed != receipt.get("receipt_hash") or computed != lock["expected_receipt_hash"]:
        raise CandidateBuildError("Ticket 1 canonical receipt hash mismatch")
    if receipt.get("receipt_contract") != lock["receipt_contract"]:
        raise CandidateBuildError("Ticket 1 receipt contract mismatch")
    if receipt.get("reviewed_contract") != lock["reviewed_contract"]:
        raise CandidateBuildError("Ticket 1 reviewed contract mismatch")
    if receipt.get("ticket") != lock["upstream_ticket"]:
        raise CandidateBuildError("Ticket 1 ticket identity mismatch")
    if receipt.get("authority") != "validation_evidence":
        raise CandidateBuildError("Ticket 1 receipt authority mismatch")
    if receipt.get("promotion_state") != "evidence_only":
        raise CandidateBuildError("Ticket 1 receipt promotion state mismatch")
    review = receipt.get("independent_review")
    if review != {"logic_errors": 0, "security_concerns": 0, "verdict": "PASS"}:
        raise CandidateBuildError("Ticket 1 independent review is not a clean PASS")
    toxic = receipt.get("toxic_tests")
    if not isinstance(toxic, dict) or toxic.get("passed") != 64:
        raise CandidateBuildError("Ticket 1 toxic-test count mismatch")
    artifacts = receipt.get("pinned_artifacts")
    if not isinstance(artifacts, dict) or len(artifacts) != 8:
        raise CandidateBuildError("Ticket 1 receipt must pin exactly eight artifacts")
    return receipt


def _read_no_follow_from_root(root: Path, parts: tuple[str, ...]) -> bytes:
    if not parts or any(part in {"", ".", ".."} for part in parts):
        raise CandidateBuildError("trusted artifact path is malformed")
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    file_flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
    opened: list[int] = []
    try:
        current = os.open(os.fspath(root), directory_flags)
        opened.append(current)
        for component in parts[:-1]:
            current = os.open(component, directory_flags, dir_fd=current)
            opened.append(current)
        file_fd = os.open(parts[-1], file_flags, dir_fd=current)
        opened.append(file_fd)
        if not stat.S_ISREG(os.fstat(file_fd).st_mode):
            raise CandidateBuildError("trusted artifact is not a regular file")
        chunks: list[bytes] = []
        while True:
            chunk = os.read(file_fd, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)
    except CandidateBuildError:
        raise
    except (OSError, TypeError, ValueError) as exc:
        raise CandidateBuildError(f"cannot read trusted artifact without following links: {exc}") from exc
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
            raise CandidateBuildError(f"cannot close trusted artifact descriptor: {close_error}")


def _read_pinned_artifact(repository_root: Path, name: str, declared: str) -> bytes:
    path = Path(declared)
    if path.is_absolute():
        if name != "pinned_source" or path != EXPECTED_PINNED_SOURCE:
            raise CandidateBuildError("absolute trusted artifact path is forbidden")
        return _read_no_follow_from_root(Path("/"), path.parts[1:])
    if any(part in {"", ".", ".."} for part in path.parts):
        raise CandidateBuildError("repository-relative trusted artifact path is malformed")
    return _read_no_follow_from_root(repository_root, path.parts)


def verify_pinned_ticket1_artifacts(
    receipt: dict[str, Any], repository_root: Path | None = None
) -> dict[str, bytes]:
    root = repository_root or resolve_repository_root()
    artifacts = receipt["pinned_artifacts"]
    expected_names = {
        "builder",
        "closeout_report",
        "contract_doctrine",
        "fixture",
        "pinned_source",
        "schema",
        "toxic_tests",
        "validator",
    }
    if set(artifacts) != expected_names:
        raise CandidateBuildError("Ticket 1 artifact names do not match the exact set")
    verified: dict[str, bytes] = {}
    for name, artifact in artifacts.items():
        if not isinstance(artifact, dict) or set(artifact) != {"path", "sha256"}:
            raise CandidateBuildError(f"Ticket 1 artifact {name} has invalid metadata")
        declared_path, expected_hash = artifact["path"], artifact["sha256"]
        if not isinstance(declared_path, str) or not isinstance(expected_hash, str):
            raise CandidateBuildError(f"Ticket 1 artifact {name} metadata has wrong types")
        raw = _read_pinned_artifact(root, name, declared_path)
        if hashlib.sha256(raw).hexdigest() != expected_hash:
            raise CandidateBuildError(f"Ticket 1 artifact {name} SHA-256 mismatch")
        verified[name] = raw
    return verified


def _parse_fixture_bytes(raw: bytes) -> dict[str, Any]:
    try:
        fixture = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_strict_pairs,
            parse_constant=_strict_constant,
            parse_float=_strict_float,
        )
    except CandidateBuildError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise CandidateBuildError(f"invalid Ticket 1 fixture JSON: {exc}") from exc
    if not isinstance(fixture, dict):
        raise CandidateBuildError("Ticket 1 fixture root must be an object")
    return fixture


def load_validated_witnesses(
    artifacts: dict[str, bytes], receipt: dict[str, Any]
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    fixture = _parse_fixture_bytes(artifacts["fixture"])
    if fixture.get("contract") != "mettaext.scene_source_witness.v0.1":
        raise CandidateBuildError("Ticket 1 fixture contract mismatch")
    if fixture.get("authority") != "structured_witness":
        raise CandidateBuildError("Ticket 1 fixture authority mismatch")
    if fixture.get("promotion_state") != "evidence_only":
        raise CandidateBuildError("Ticket 1 fixture promotion state mismatch")
    witnesses = fixture.get("witnesses")
    extraction = fixture.get("extraction")
    if not isinstance(witnesses, list) or not isinstance(extraction, dict):
        raise CandidateBuildError("Ticket 1 fixture witness structure is malformed")
    if extraction.get("witness_count") != len(witnesses) or len(witnesses) != 80:
        raise CandidateBuildError("Ticket 1 fixture witness count mismatch")
    source = fixture.get("source")
    if not isinstance(source, dict) or source.get("sha256") != receipt["pinned_artifacts"]["pinned_source"]["sha256"]:
        raise CandidateBuildError("Ticket 1 fixture source binding mismatch")
    seen: set[str] = set()
    previous = -1
    for index, witness in enumerate(witnesses):
        if not isinstance(witness, dict):
            raise CandidateBuildError(f"Ticket 1 witness {index} is not an object")
        witness_id = witness.get("witness_id")
        surface = witness.get("surface")
        span = witness.get("source_span")
        if not isinstance(witness_id, str) or not isinstance(surface, str) or not surface:
            raise CandidateBuildError(f"Ticket 1 witness {index} identity is malformed")
        if witness_id in seen:
            raise CandidateBuildError(f"Ticket 1 witness ID is duplicated: {witness_id}")
        if not isinstance(span, dict) or not _is_plain_int(span.get("byte_start")):
            raise CandidateBuildError(f"Ticket 1 witness {index} span is malformed")
        if span["byte_start"] <= previous:
            raise CandidateBuildError("Ticket 1 witnesses are not in source order")
        seen.add(witness_id)
        previous = span["byte_start"]
    return fixture, witnesses


def load_trusted_ticket1_state() -> dict[str, Any]:
    root = resolve_repository_root()
    _, lock = load_strict_json_bytes(root / LOCK_RELATIVE)
    validate_trusted_lock(lock)
    receipt_bytes, _ = load_strict_json_bytes(root / RECEIPT_RELATIVE)
    receipt = validate_ticket1_receipt(lock, receipt_bytes)
    artifacts = verify_pinned_ticket1_artifacts(receipt, root)
    fixture, witnesses = load_validated_witnesses(artifacts, receipt)
    return {
        "repository_root": root,
        "lock": lock,
        "receipt": receipt,
        "receipt_bytes": receipt_bytes,
        "artifacts": artifacts,
        "fixture": fixture,
        "witnesses": witnesses,
    }


def group_exact_surfaces(witnesses: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: OrderedDict[str, list[str]] = OrderedDict()
    for witness in witnesses:
        groups.setdefault(witness["surface"], []).append(witness["witness_id"])
    return [
        {"surface": surface, "witness_ids": witness_ids}
        for surface, witness_ids in groups.items()
    ]


def canonical_candidate_body(candidate: dict[str, Any]) -> bytes:
    body = {key: value for key, value in candidate.items() if key != "candidate_id"}
    try:
        return json.dumps(
            body,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, RecursionError) as exc:
        raise CandidateBuildError(f"candidate body cannot be canonicalized: {exc}") from exc


def compute_candidate_id(candidate_body: bytes) -> str:
    return "candidate.entity_reference." + hashlib.sha256(candidate_body).hexdigest()


def build_candidate_fragment() -> dict[str, Any]:
    trusted = load_trusted_ticket1_state()
    groups = group_exact_surfaces(trusted["witnesses"])
    candidates: list[dict[str, Any]] = []
    for group in groups:
        count = len(group["witness_ids"])
        candidate: dict[str, Any] = {
            "candidate_type": "entity_reference_candidate",
            "surface": group["surface"],
            "proposed_kind": "unknown_entity_like",
            "confidence_basis_points": 0,
            "rationale_codes": [
                "repeated_surface" if count > 1 else "single_surface",
                "unresolved_semantic_kind",
            ],
            "witness_ids": group["witness_ids"],
            "occurrence_count": count,
        }
        candidate["candidate_id"] = compute_candidate_id(canonical_candidate_body(candidate))
        candidates.append(candidate)
    fixture = trusted["fixture"]
    lock = trusted["lock"]
    receipt = trusted["receipt"]
    return {
        "contract": "mettaext.pass2_candidate_fragment.v0.1",
        "authority": "semantic_candidate",
        "promotion_state": "proposal_only",
        "upstream": {
            "receipt_contract": receipt["receipt_contract"],
            "receipt_hash": lock["expected_receipt_hash"],
            "receipt_file_sha256": lock["expected_receipt_file_sha256"],
            "witness_contract": fixture["contract"],
            "witness_fixture_sha256": receipt["pinned_artifacts"]["fixture"]["sha256"],
            "source_sha256": fixture["source"]["sha256"],
        },
        "producer": {
            "system": "mettaext",
            "component": "pass2_candidate_builder",
            "version": "0.1.0",
        },
        "candidate_set": {
            "ordering": "ascending_first_witness_byte_start_then_candidate_id",
            "confidence_scale": "integer_basis_points_0_to_10000",
            "candidate_count": len(candidates),
        },
        "candidates": candidates,
    }


def serialize_canonical_json(fragment: dict[str, Any]) -> bytes:
    try:
        return (
            json.dumps(
                fragment,
                indent=2,
                sort_keys=True,
                ensure_ascii=False,
                allow_nan=False,
            )
            + "\n"
        ).encode("utf-8")
    except (TypeError, ValueError, RecursionError) as exc:
        raise CandidateBuildError(f"candidate fragment cannot be serialized: {exc}") from exc


def validate_requested_output_path(repository_root: Path, supplied: str) -> Path:
    try:
        candidate = Path(supplied)
    except (TypeError, ValueError, OSError) as exc:
        raise CandidateBuildError(f"invalid candidate output path: {exc}") from exc
    if candidate.is_absolute() or candidate != AUTHORIZED_OUTPUT:
        raise CandidateBuildError("candidate output must be the single authorized repository-relative path")
    if len(candidate.parts) != 3 or any(part in {"", ".", ".."} for part in candidate.parts):
        raise CandidateBuildError("candidate output path traversal or nesting is forbidden")
    if not candidate.name.endswith(".candidate-fragment.v0.1.json"):
        raise CandidateBuildError("candidate output filename does not match the v0.1 artifact class")
    root = Path(os.path.abspath(repository_root))
    for parent in (root / "candidates", root / "candidates/pass2"):
        if parent.exists() and (parent.is_symlink() or not parent.is_dir()):
            raise CandidateBuildError("candidate output directory is a symlink or non-directory")
    output = root / candidate
    if output.exists() and (output.is_symlink() or not output.is_file()):
        raise CandidateBuildError("candidate output destination is a symlink or non-regular file")
    return output


def _write_all(fd: int, data: bytes) -> None:
    view = memoryview(data)
    while view:
        written = os.write(fd, view)
        if written <= 0:
            raise OSError("candidate output write made no progress")
        view = view[written:]


def write_candidate_atomically(
    output_path: Path, data: bytes, *, repository_root: Path | None = None
) -> None:
    root = Path(os.path.abspath(repository_root or resolve_repository_root()))
    expected = validate_requested_output_path(root, os.path.relpath(output_path, root))
    if expected != Path(os.path.abspath(output_path)):
        raise CandidateBuildError("candidate output path changed during validation")
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    opened: list[int] = []
    temp_name = f".{output_path.name}.tmp.{os.getpid()}"
    temp_created = False
    try:
        root_fd = os.open(os.fspath(root), directory_flags)
        opened.append(root_fd)
        current = root_fd
        for component in OUTPUT_PARENT.parts:
            try:
                os.mkdir(component, mode=0o755, dir_fd=current)
            except FileExistsError:
                pass
            current = os.open(component, directory_flags, dir_fd=current)
            opened.append(current)
        try:
            existing = os.stat(output_path.name, dir_fd=current, follow_symlinks=False)
        except FileNotFoundError:
            existing = None
        if existing is not None and not stat.S_ISREG(existing.st_mode):
            raise CandidateBuildError("candidate destination is not a regular file")
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
        temp_fd = os.open(temp_name, flags, 0o644, dir_fd=current)
        opened.append(temp_fd)
        temp_created = True
        _write_all(temp_fd, data)
        os.fsync(temp_fd)
        os.close(temp_fd)
        opened.remove(temp_fd)
        os.replace(temp_name, output_path.name, src_dir_fd=current, dst_dir_fd=current)
        temp_created = False
        os.fsync(current)
    except CandidateBuildError:
        raise
    except (OSError, TypeError, ValueError) as exc:
        raise CandidateBuildError(f"cannot atomically write candidate output: {exc}") from exc
    finally:
        primary_active = sys.exc_info()[0] is not None
        cleanup_error: OSError | None = None
        if temp_created and opened:
            try:
                os.unlink(temp_name, dir_fd=opened[-1])
            except OSError as exc:
                cleanup_error = exc
        for fd in reversed(opened):
            try:
                os.close(fd)
            except OSError as exc:
                if cleanup_error is None:
                    cleanup_error = exc
        if cleanup_error is not None and not primary_active:
            raise CandidateBuildError(f"candidate output cleanup failed: {cleanup_error}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", help="Repository-relative candidate path beneath candidates/pass2/")
    args = parser.parse_args()
    root = resolve_repository_root()
    output = validate_requested_output_path(root, args.output)
    data = serialize_canonical_json(build_candidate_fragment())
    write_candidate_atomically(output, data, repository_root=root)
    print(f"CANDIDATE_OUTPUT={output}")
    print(f"CANDIDATE_SHA256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
