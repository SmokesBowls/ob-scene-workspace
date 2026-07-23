#!/usr/bin/env python3
"""Independently validate the deterministic Pass 2 candidate fragment."""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import math
import os
import re
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any


BASELINE_COMMIT = "3bb9b85be7949b299ff12ab67fffe246363a1581"
EXPECTED_RECEIPT_HASH = "901bea232c182d78f79e4af80e3f56f0077808c2d7ecdd58c76ce70928960893"
EXPECTED_RECEIPT_FILE_SHA256 = "46e477869e3849591c5bbf04bae41400c3dcab5974c142e444626c9960e16763"
EXPECTED_PINNED_SOURCE = Path(
    "/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md"
)
LOCK_RELATIVE = Path("config/pass2/trusted_ticket1_upstream.lock.json")
RECEIPT1_RELATIVE = Path(
    "evidence/mettaext-scene-source-witness-v0.1/ticket-1.validation-receipt.v0.1.json"
)
FIXTURE2_RELATIVE = Path(
    "fixtures/pass2_candidate_fragment/scene_01.candidate-fragment.v0.1.json"
)
OUTPUT2_RELATIVE = Path(
    "candidates/pass2/scene_01.candidate-fragment.v0.1.json"
)
RECEIPT2_RELATIVE = Path(
    "evidence/mettaext-pass2-candidate-fragment-v0.1/ticket-2.validation-receipt.v0.1.json"
)
TOXIC_TESTS_EXPECTED = 63
PINNED_TOXIC_TEST_NODE_IDS = (
    'tests/pass2/test_pass2_candidate_fragment.py::test_ticket2_implementation_paths_begin_red',
    'tests/pass2/test_pass2_candidate_fragment.py::test_repository_root_is_derived_from_code_location_not_cwd_or_environment',
    'tests/pass2/test_pass2_candidate_fragment.py::test_builder_verifies_fixed_ticket1_chain_and_all_eight_artifacts',
    'tests/pass2/test_pass2_candidate_fragment.py::test_builder_creates_one_unknown_candidate_per_distinct_surface_in_first_occurrence_order',
    'tests/pass2/test_pass2_candidate_fragment.py::test_builder_groups_every_exact_surface_and_preserves_source_order',
    'tests/pass2/test_pass2_candidate_fragment.py::test_builder_candidate_ids_bind_full_canonical_body_sha256',
    'tests/pass2/test_pass2_candidate_fragment.py::test_builder_is_byte_deterministic_and_accounts_for_all_witnesses',
    'tests/pass2/test_pass2_candidate_fragment.py::test_builder_source_contains_no_legacy_pass3_world_rules_or_authority_wiring',
    'tests/pass2/test_pass2_candidate_fragment.py::test_builder_cli_accepts_only_candidate_output_path',
    'tests/pass2/test_pass2_candidate_fragment.py::test_output_path_rejects_absolute_traversal_and_non_candidate_paths',
    'tests/pass2/test_pass2_candidate_fragment.py::test_output_path_rejects_symlink_redirection',
    'tests/pass2/test_pass2_candidate_fragment.py::test_atomic_writer_writes_only_validated_candidate_destination',
    'tests/pass2/test_pass2_candidate_fragment.py::test_fixed_trusted_input_loaders_reject_symlink_redirection',
    'tests/pass2/test_pass2_candidate_fragment.py::test_strict_json_rejects_duplicate_keys_and_nonfinite_numbers',
    'tests/pass2/test_pass2_candidate_fragment.py::test_lock_rejects_missing_malformed_altered_or_extra_fields',
    'tests/pass2/test_pass2_candidate_fragment.py::test_receipt_rejects_altered_file_bytes_and_incorrect_canonical_hash',
    'tests/pass2/test_pass2_candidate_fragment.py::test_altered_pinned_artifact_is_rejected',
    'tests/pass2/test_pass2_candidate_fragment.py::test_validator_accepts_builder_fragment_and_replays_complete_partition',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-fabricated|unknown]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-duplicate]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-more than one|duplicate]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-surface]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-omitted|partition|occurrence|witness]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-candidate|duplicate]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-candidate count]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-occurrence count]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-ordering]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-witness.*order]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-rationale]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-confidence]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-confidence|integer]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-proposed kind]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-candidate ID0]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_candidate_toxics_fail_closed[<lambda>-candidate ID1]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recomputed_id_over_wrong_body_is_rejected',
    'tests/pass2/test_pass2_candidate_fragment.py::test_same_digest_for_different_canonical_bodies_is_rejected',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[accepted]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[acceptance]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[present]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[presence]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[admitted]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[runtime_admitted]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[spawn]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[spawnable]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[render]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[renderable]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[execution]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[executable]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[canon]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[canonical_truth]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[promotion]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[promoted]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[osp]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[runtime]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[dispatch]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_recursive_authority_claims_are_rejected[world_rules]',
    'tests/pass2/test_pass2_candidate_fragment.py::test_unknown_extra_fields_are_closed_world_rejected',
    'tests/pass2/test_pass2_candidate_fragment.py::test_upstream_metadata_must_equal_trusted_material',
    'tests/pass2/test_pass2_candidate_fragment.py::test_validator_does_not_import_builder_or_legacy_routes',
    'tests/pass2/test_pass2_candidate_fragment.py::test_fixture_and_output_mismatch_is_rejected',
    'tests/pass2/test_pass2_candidate_fragment.py::test_attempted_trust_anchor_override_is_not_a_cli_capability',
    'tests/pass2/test_pass2_candidate_fragment.py::test_declared_ticket2_test_total_matches_collected_suite',
    'tests/pass2/test_pass2_candidate_fragment.py::test_committed_fixture_and_operational_output_are_independently_valid_and_identical',
)
ENGAIN_ROOT = Path("/home/mytruelove/Desktop/burdens_of_a_forgotten_past/EngAIn")
ENGAIN_BASELINE_COMMIT = "a1deabf3a7a54626b2f3b237a6a0b5bef1d6a5e5"
ENGAIN_PROTECTED_FILES = (
    "tier3/mettaext/passroom/pass2_enhanced.py",
    "tier3/mettaext/passroom/pass2_entity_filter.py",
    "tier3/mettaext/passroom/pass2_event_builder.py",
    "tier3/mettaext/passroom/pass3_merge.py",
    "tier3/mettaext/pipeline_runner.py",
)
WORKSPACE_PROTECTED_FILES = (
    "config/pass2/trusted_ticket1_upstream.lock.json",
    "contracts/mettaext-pass2-candidate-fragment-v0.1/README.md",
    "contracts/mettaext-pass2-candidate-fragment-v0.1/mettaext.pass2_candidate_fragment.v0.1.schema.json",
    "contracts/mettaext-pass2-candidate-fragment-v0.1/mettaext.pass2_trusted_upstream.v0.1.schema.json",
)

# Exact field-name concepts forbidden at any depth. Closed-world checks are separate.
FORBIDDEN_AUTHORITY_FIELDS = frozenset(
    {
        "accepted",
        "acceptance",
        "present",
        "presence",
        "admitted",
        "runtime_admitted",
        "spawn",
        "spawnable",
        "render",
        "renderable",
        "execution",
        "executable",
        "canon",
        "canonical_truth",
        "promotion",
        "promoted",
        "osp",
        "runtime",
        "dispatch",
        "world_rules",
    }
)
ROOT_FIELDS = {
    "contract",
    "authority",
    "promotion_state",
    "upstream",
    "producer",
    "candidate_set",
    "candidates",
}
UPSTREAM_FIELDS = {
    "receipt_contract",
    "receipt_hash",
    "receipt_file_sha256",
    "witness_contract",
    "witness_fixture_sha256",
    "source_sha256",
}
PRODUCER_FIELDS = {"system", "component", "version"}
CANDIDATE_SET_FIELDS = {"ordering", "confidence_scale", "candidate_count"}
CANDIDATE_FIELDS = {
    "candidate_id",
    "candidate_type",
    "surface",
    "proposed_kind",
    "confidence_basis_points",
    "rationale_codes",
    "witness_ids",
    "occurrence_count",
}
WITNESS_ID_RE = re.compile(r"^witness\.surface_candidate\.[0-9a-f]{24}$")
CANDIDATE_ID_RE = re.compile(r"^candidate\.entity_reference\.[0-9a-f]{64}$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


class CandidateValidationError(ValueError):
    """Raised when Ticket 2 validation must fail closed."""


class CandidateCollisionError(CandidateValidationError):
    """Raised when one digest is observed for two different canonical bodies."""


def resolve_repository_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _strict_constant(value: str) -> Any:
    raise CandidateValidationError(f"invalid non-finite JSON number: {value}")


def _strict_float(value: str) -> float:
    parsed = float(value)
    if not math.isfinite(parsed):
        raise CandidateValidationError(f"invalid non-finite JSON number: {value}")
    return parsed


def _strict_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise CandidateValidationError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def strict_json_loads(data: bytes) -> Any:
    try:
        return json.loads(
            data.decode("utf-8"),
            object_pairs_hook=_strict_pairs,
            parse_constant=_strict_constant,
            parse_float=_strict_float,
        )
    except CandidateValidationError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise CandidateValidationError(f"invalid strict JSON: {exc}") from exc


def load_fixed_trusted_file(path: Path, label: str) -> bytes:
    try:
        absolute = Path(os.path.abspath(path))
        return _read_no_follow(Path("/"), absolute.parts[1:])
    except CandidateValidationError:
        raise
    except (OSError, TypeError, ValueError) as exc:
        raise CandidateValidationError(f"cannot read fixed trusted {label}: {exc}") from exc


def _plain_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def verify_lock_bytes_and_fields(lock_bytes: bytes) -> dict[str, Any]:
    lock = strict_json_loads(lock_bytes)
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
        raise CandidateValidationError("trusted lock closed field set mismatch")
    constants = {
        "lock_contract": "mettaext.pass2_trusted_upstream.v0.1",
        "upstream_ticket": "mettaext-scene-source-witness-v0.1",
        "receipt_contract": "mettaext.ticket_validation_receipt.v0.1",
        "reviewed_contract": "mettaext.scene_source_witness.v0.1",
        "expected_receipt_hash": EXPECTED_RECEIPT_HASH,
        "expected_receipt_file_sha256": EXPECTED_RECEIPT_FILE_SHA256,
    }
    if not _plain_int(lock["version"]) or lock["version"] != 1:
        raise CandidateValidationError("trusted lock version mismatch")
    for key, expected in constants.items():
        if lock[key] != expected:
            raise CandidateValidationError(f"trusted lock field {key} mismatch")
    return lock


def _canonical_compact(value: Any) -> bytes:
    try:
        return json.dumps(
            value,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, RecursionError) as exc:
        raise CandidateValidationError(f"value cannot be canonicalized: {exc}") from exc


def verify_receipt_file_and_canonical_hash(
    lock: dict[str, Any], receipt_bytes: bytes
) -> dict[str, Any]:
    actual_file_hash = hashlib.sha256(receipt_bytes).hexdigest()
    if actual_file_hash != lock["expected_receipt_file_sha256"]:
        raise CandidateValidationError("Ticket 1 receipt file SHA-256 mismatch")
    receipt = strict_json_loads(receipt_bytes)
    if not isinstance(receipt, dict) or "receipt_hash" not in receipt:
        raise CandidateValidationError("Ticket 1 receipt root or hash is malformed")
    material = dict(receipt)
    embedded = material.pop("receipt_hash")
    computed = hashlib.sha256(_canonical_compact(material)).hexdigest()
    if computed != embedded or computed != lock["expected_receipt_hash"]:
        raise CandidateValidationError("Ticket 1 canonical receipt hash mismatch")
    constants = {
        "receipt_contract": lock["receipt_contract"],
        "reviewed_contract": lock["reviewed_contract"],
        "ticket": lock["upstream_ticket"],
        "authority": "validation_evidence",
        "promotion_state": "evidence_only",
    }
    for key, expected in constants.items():
        if receipt.get(key) != expected:
            raise CandidateValidationError(f"Ticket 1 receipt field {key} mismatch")
    if receipt.get("independent_review") != {
        "logic_errors": 0,
        "security_concerns": 0,
        "verdict": "PASS",
    }:
        raise CandidateValidationError("Ticket 1 review is not a clean PASS")
    toxic = receipt.get("toxic_tests")
    if not isinstance(toxic, dict) or toxic.get("passed") != 64:
        raise CandidateValidationError("Ticket 1 toxic-test total mismatch")
    artifacts = receipt.get("pinned_artifacts")
    if not isinstance(artifacts, dict) or len(artifacts) != 8:
        raise CandidateValidationError("Ticket 1 must pin exactly eight artifacts")
    return receipt


def verify_artifact_digest(name: str, raw: bytes, expected_sha256: str) -> None:
    if not isinstance(expected_sha256, str) or not HEX64_RE.fullmatch(expected_sha256):
        raise CandidateValidationError(f"Ticket 1 artifact {name} has malformed digest")
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise CandidateValidationError(f"Ticket 1 artifact {name} SHA-256 mismatch")


def _read_no_follow(root: Path, parts: tuple[str, ...]) -> bytes:
    if not parts or any(part in {"", ".", ".."} for part in parts):
        raise CandidateValidationError("trusted artifact path is malformed")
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
            raise CandidateValidationError("trusted artifact is not a regular file")
        chunks: list[bytes] = []
        while True:
            chunk = os.read(file_fd, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)
    except CandidateValidationError:
        raise
    except (OSError, TypeError, ValueError) as exc:
        raise CandidateValidationError(f"cannot read trusted artifact without following links: {exc}") from exc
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
            raise CandidateValidationError(f"cannot close trusted artifact descriptor: {close_error}")


def _read_receipt_artifact(root: Path, name: str, declared_path: str) -> bytes:
    path = Path(declared_path)
    if path.is_absolute():
        # The sealed upstream receipt has one historical absolute source pin.
        # It is accepted only at this exact identity and remains digest-bound.
        if name != "pinned_source" or path != EXPECTED_PINNED_SOURCE:
            raise CandidateValidationError("absolute trusted artifact path is forbidden")
        return _read_no_follow(Path("/"), path.parts[1:])
    if any(part in {"", ".", ".."} for part in path.parts):
        raise CandidateValidationError("repository-relative artifact path is malformed")
    return _read_no_follow(root, path.parts)


def verify_all_ticket1_artifacts(
    receipt: dict[str, Any], repository_root: Path
) -> dict[str, bytes]:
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
        raise CandidateValidationError("Ticket 1 artifact-name set mismatch")
    result: dict[str, bytes] = {}
    for name, metadata in artifacts.items():
        if not isinstance(metadata, dict) or set(metadata) != {"path", "sha256"}:
            raise CandidateValidationError(f"Ticket 1 artifact {name} metadata is malformed")
        path, expected = metadata["path"], metadata["sha256"]
        if not isinstance(path, str):
            raise CandidateValidationError(f"Ticket 1 artifact {name} path must be text")
        raw = _read_receipt_artifact(repository_root, name, path)
        verify_artifact_digest(name, raw, expected)
        result[name] = raw
    return result


def _expected_witness_id(
    source_sha256: str, byte_start: int, byte_end: int, surface: str
) -> str:
    material = f"{source_sha256}\0{byte_start}\0{byte_end}\0{surface}".encode("utf-8")
    return "witness.surface_candidate." + hashlib.sha256(material).hexdigest()[:24]


def _char_byte_offsets(text: str) -> list[int]:
    offsets = [0]
    total = 0
    for character in text:
        total += len(character.encode("utf-8"))
        offsets.append(total)
    return offsets


def reconstruct_witness_index(
    fixture_bytes: bytes, source_bytes: bytes
) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, dict[str, Any]]]:
    fixture = strict_json_loads(fixture_bytes)
    if not isinstance(fixture, dict):
        raise CandidateValidationError("Ticket 1 witness fixture root must be an object")
    constants = {
        "contract": "mettaext.scene_source_witness.v0.1",
        "authority": "structured_witness",
        "promotion_state": "evidence_only",
    }
    for key, expected in constants.items():
        if fixture.get(key) != expected:
            raise CandidateValidationError(f"Ticket 1 fixture field {key} mismatch")
    source = fixture.get("source")
    extraction = fixture.get("extraction")
    witnesses = fixture.get("witnesses")
    if not isinstance(source, dict) or not isinstance(extraction, dict) or not isinstance(witnesses, list):
        raise CandidateValidationError("Ticket 1 fixture structure is malformed")
    source_sha = hashlib.sha256(source_bytes).hexdigest()
    if source.get("sha256") != source_sha:
        raise CandidateValidationError("Ticket 1 source SHA-256 binding mismatch")
    if extraction.get("witness_count") != len(witnesses) or len(witnesses) != 80:
        raise CandidateValidationError("Ticket 1 witness count must be exactly 80")
    try:
        text = source_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise CandidateValidationError("Ticket 1 source is not UTF-8") from exc
    offsets = _char_byte_offsets(text)
    index: dict[str, dict[str, Any]] = {}
    previous_end = 0
    for position, witness in enumerate(witnesses):
        if not isinstance(witness, dict) or set(witness) != {
            "witness_id",
            "kind",
            "surface",
            "source_span",
        }:
            raise CandidateValidationError(f"Ticket 1 witness {position} field set mismatch")
        witness_id = witness["witness_id"]
        surface = witness["surface"]
        span = witness["source_span"]
        if not isinstance(witness_id, str) or not WITNESS_ID_RE.fullmatch(witness_id):
            raise CandidateValidationError(f"Ticket 1 witness {position} ID is malformed")
        if witness_id in index:
            raise CandidateValidationError(f"duplicate Ticket 1 witness ID: {witness_id}")
        if witness["kind"] != "surface_candidate" or not isinstance(surface, str) or not surface:
            raise CandidateValidationError(f"Ticket 1 witness {position} surface is malformed")
        if not isinstance(span, dict) or set(span) != {
            "byte_start",
            "byte_end",
            "char_start",
            "char_end",
            "line",
            "column_start",
            "column_end",
        }:
            raise CandidateValidationError(f"Ticket 1 witness {position} span field set mismatch")
        values = [span[key] for key in span]
        if not all(_plain_int(value) for value in values):
            raise CandidateValidationError(f"Ticket 1 witness {position} span must use integers")
        byte_start, byte_end = span["byte_start"], span["byte_end"]
        char_start, char_end = span["char_start"], span["char_end"]
        if byte_start < previous_end or not (0 <= byte_start < byte_end <= len(source_bytes)):
            raise CandidateValidationError("Ticket 1 witness byte ordering or range mismatch")
        if not (0 <= char_start < char_end <= len(text)):
            raise CandidateValidationError("Ticket 1 witness character range mismatch")
        if offsets[char_start] != byte_start or offsets[char_end] != byte_end:
            raise CandidateValidationError("Ticket 1 witness byte/character span mismatch")
        try:
            from_bytes = source_bytes[byte_start:byte_end].decode("utf-8")
        except UnicodeDecodeError as exc:
            raise CandidateValidationError("Ticket 1 witness byte span is not UTF-8 aligned") from exc
        if from_bytes != surface or text[char_start:char_end] != surface:
            raise CandidateValidationError("Ticket 1 witness surface reconstruction mismatch")
        if witness_id != _expected_witness_id(source_sha, byte_start, byte_end, surface):
            raise CandidateValidationError("Ticket 1 witness ID reconstruction mismatch")
        index[witness_id] = {"position": position, **witness}
        previous_end = byte_end
    return fixture, witnesses, index


def _load_trusted_state() -> dict[str, Any]:
    root = resolve_repository_root()
    lock_bytes = load_fixed_trusted_file(root / LOCK_RELATIVE, "lock")
    lock = verify_lock_bytes_and_fields(lock_bytes)
    receipt_bytes = load_fixed_trusted_file(root / RECEIPT1_RELATIVE, "receipt")
    receipt = verify_receipt_file_and_canonical_hash(lock, receipt_bytes)
    artifacts = verify_all_ticket1_artifacts(receipt, root)
    fixture, witnesses, witness_index = reconstruct_witness_index(
        artifacts["fixture"], artifacts["pinned_source"]
    )
    return {
        "root": root,
        "lock": lock,
        "lock_bytes": lock_bytes,
        "receipt": receipt,
        "receipt_bytes": receipt_bytes,
        "artifacts": artifacts,
        "fixture": fixture,
        "witnesses": witnesses,
        "witness_index": witness_index,
    }


def reject_authority_fields_recursively(value: Any) -> None:
    stack: list[tuple[Any, str, int]] = [(value, "$", 0)]
    while stack:
        current, path, depth = stack.pop()
        if depth > 128:
            raise CandidateValidationError("candidate nesting exceeds maximum depth")
        if isinstance(current, dict):
            for key, item in current.items():
                child = f"{path}.{key}"
                if key in FORBIDDEN_AUTHORITY_FIELDS:
                    raise CandidateValidationError(
                        f"forbidden authority field {key!r} at {child}"
                    )
                stack.append((item, child, depth + 1))
        elif isinstance(current, list):
            for index, item in enumerate(current):
                stack.append((item, f"{path}[{index}]", depth + 1))


def _require_exact_fields(value: Any, expected: set[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise CandidateValidationError(f"closed-world field set mismatch for {label}")
    return value


def validate_fragment_closed_world(fragment: Any) -> dict[str, Any]:
    root = _require_exact_fields(fragment, ROOT_FIELDS, "fragment")
    _require_exact_fields(root["upstream"], UPSTREAM_FIELDS, "upstream")
    _require_exact_fields(root["producer"], PRODUCER_FIELDS, "producer")
    _require_exact_fields(root["candidate_set"], CANDIDATE_SET_FIELDS, "candidate_set")
    candidates = root["candidates"]
    if not isinstance(candidates, list) or not candidates:
        raise CandidateValidationError("candidate array must be non-empty")
    for index, candidate in enumerate(candidates):
        _require_exact_fields(candidate, CANDIDATE_FIELDS, f"candidate {index}")
    return root


def _canonical_candidate_body(candidate: dict[str, Any]) -> bytes:
    body = {key: value for key, value in candidate.items() if key != "candidate_id"}
    return _canonical_compact(body)


def recompute_candidate_id(candidate: dict[str, Any]) -> tuple[str, bytes]:
    body = _canonical_candidate_body(candidate)
    return "candidate.entity_reference." + hashlib.sha256(body).hexdigest(), body


def register_digest(table: dict[str, bytes], digest: str, canonical_body: bytes) -> None:
    existing = table.get(digest)
    if existing is not None and existing != canonical_body:
        raise CandidateCollisionError(
            "same candidate ID maps to different canonical bodies"
        )
    table[digest] = canonical_body


def _expected_upstream(trusted: dict[str, Any]) -> dict[str, str]:
    return {
        "receipt_contract": trusted["receipt"]["receipt_contract"],
        "receipt_hash": trusted["lock"]["expected_receipt_hash"],
        "receipt_file_sha256": trusted["lock"]["expected_receipt_file_sha256"],
        "witness_contract": trusted["fixture"]["contract"],
        "witness_fixture_sha256": trusted["receipt"]["pinned_artifacts"]["fixture"]["sha256"],
        "source_sha256": trusted["fixture"]["source"]["sha256"],
    }


def verify_candidate_grouping(
    fragment: dict[str, Any], trusted: dict[str, Any]
) -> tuple[int, int]:
    candidates = fragment["candidates"]
    witness_index = trusted["witness_index"]
    expected_groups: dict[str, list[str]] = {}
    expected_surface_order: list[str] = []
    for witness in trusted["witnesses"]:
        surface = witness["surface"]
        if surface not in expected_groups:
            expected_groups[surface] = []
            expected_surface_order.append(surface)
        expected_groups[surface].append(witness["witness_id"])

    if fragment["candidate_set"]["candidate_count"] != len(candidates):
        raise CandidateValidationError("candidate count does not match candidate array")
    if len(candidates) != len(expected_surface_order):
        raise CandidateValidationError("candidate count does not match distinct witness surfaces")
    if [candidate["surface"] for candidate in candidates] != expected_surface_order:
        raise CandidateValidationError("candidate ordering does not follow first witness occurrence")

    global_citations: set[str] = set()
    digest_table: dict[str, bytes] = {}
    occurrence_count = 0
    for index, candidate in enumerate(candidates):
        if candidate["candidate_type"] != "entity_reference_candidate":
            raise CandidateValidationError(f"candidate {index} type mismatch")
        surface = candidate["surface"]
        if not isinstance(surface, str) or not surface:
            raise CandidateValidationError(f"candidate {index} surface must be non-empty text")
        if candidate["proposed_kind"] != "unknown_entity_like":
            raise CandidateValidationError(f"candidate {index} proposed kind must remain unknown")
        confidence = candidate["confidence_basis_points"]
        if not _plain_int(confidence) or confidence != 0:
            raise CandidateValidationError(f"candidate {index} confidence must be integer zero basis points")
        witness_ids = candidate["witness_ids"]
        if not isinstance(witness_ids, list) or not witness_ids:
            raise CandidateValidationError(f"candidate {index} witness IDs must be a non-empty array")
        if not all(isinstance(item, str) and WITNESS_ID_RE.fullmatch(item) for item in witness_ids):
            raise CandidateValidationError(f"candidate {index} contains fabricated or malformed witness ID")
        if len(witness_ids) != len(set(witness_ids)):
            raise CandidateValidationError(f"candidate {index} contains duplicate witness citation")
        if any(witness_id in global_citations for witness_id in witness_ids):
            raise CandidateValidationError("witness cited by more than one candidate")
        unknown = [witness_id for witness_id in witness_ids if witness_id not in witness_index]
        if unknown:
            raise CandidateValidationError(f"unknown or fabricated witness ID: {unknown[0]}")
        if witness_ids != expected_groups[surface]:
            actual_surfaces = {witness_index[item]["surface"] for item in witness_ids}
            if actual_surfaces != {surface}:
                raise CandidateValidationError("candidate cites witnesses from a different surface")
            positions = [witness_index[item]["position"] for item in witness_ids]
            if positions != sorted(positions):
                raise CandidateValidationError("candidate witness IDs are not in source order")
            raise CandidateValidationError("candidate witness partition is omitted, split, or extra")
        positions = [witness_index[item]["position"] for item in witness_ids]
        if positions != sorted(positions):
            raise CandidateValidationError("candidate witness IDs are not in source order")
        occurrence = candidate["occurrence_count"]
        if not _plain_int(occurrence) or occurrence != len(witness_ids):
            raise CandidateValidationError(f"candidate {index} occurrence count mismatch")
        expected_rationale = [
            "repeated_surface" if occurrence > 1 else "single_surface",
            "unresolved_semantic_kind",
        ]
        if candidate["rationale_codes"] != expected_rationale:
            raise CandidateValidationError(f"candidate {index} rationale mismatch")
        candidate_id = candidate["candidate_id"]
        if not isinstance(candidate_id, str) or not CANDIDATE_ID_RE.fullmatch(candidate_id):
            raise CandidateValidationError(f"candidate {index} candidate ID is malformed")
        expected_id, body = recompute_candidate_id(candidate)
        if candidate_id != expected_id:
            raise CandidateValidationError(f"candidate {index} candidate ID mismatch")
        register_digest(digest_table, candidate_id.removeprefix("candidate.entity_reference."), body)
        global_citations.update(witness_ids)
        occurrence_count += occurrence

    verify_complete_witness_partition(global_citations, set(witness_index))
    return len(candidates), occurrence_count


def verify_complete_witness_partition(actual: set[str], expected: set[str]) -> None:
    if actual != expected:
        missing = expected - actual
        extra = actual - expected
        raise CandidateValidationError(
            f"complete witness partition mismatch: omitted={len(missing)} extra={len(extra)}"
        )


def verify_collision_table() -> None:
    table: dict[str, bytes] = {}
    register_digest(table, "0" * 64, b"first")
    try:
        register_digest(table, "0" * 64, b"second")
    except CandidateCollisionError:
        return
    raise CandidateValidationError("collision-table self-proof did not reject different bodies")


def _canonical_fragment_bytes(fragment: dict[str, Any]) -> bytes:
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
        raise CandidateValidationError(f"candidate fragment cannot be serialized: {exc}") from exc


def validate_candidate_fragment_bytes(fragment_bytes: bytes) -> dict[str, Any]:
    fragment = strict_json_loads(fragment_bytes)
    reject_authority_fields_recursively(fragment)
    fragment = validate_fragment_closed_world(fragment)
    constants = {
        "contract": "mettaext.pass2_candidate_fragment.v0.1",
        "authority": "semantic_candidate",
        "promotion_state": "proposal_only",
    }
    for key, expected in constants.items():
        if fragment[key] != expected:
            raise CandidateValidationError(f"fragment field {key} mismatch")
    producer = fragment["producer"]
    if producer != {
        "system": "mettaext",
        "component": "pass2_candidate_builder",
        "version": "0.1.0",
    }:
        raise CandidateValidationError("candidate producer identity mismatch")
    candidate_set = fragment["candidate_set"]
    if candidate_set.get("ordering") != "ascending_first_witness_byte_start_then_candidate_id":
        raise CandidateValidationError("candidate ordering policy mismatch")
    if candidate_set.get("confidence_scale") != "integer_basis_points_0_to_10000":
        raise CandidateValidationError("candidate confidence scale mismatch")
    if not _plain_int(candidate_set.get("candidate_count")):
        raise CandidateValidationError("candidate count must be an integer")
    if fragment_bytes != _canonical_fragment_bytes(fragment):
        raise CandidateValidationError("candidate fragment bytes are not canonical deterministic JSON")

    trusted = _load_trusted_state()
    if fragment["upstream"] != _expected_upstream(trusted):
        raise CandidateValidationError("candidate upstream metadata does not match trusted material")
    candidate_count, occurrence_count = verify_candidate_grouping(fragment, trusted)
    verify_collision_table()
    return {
        "valid": True,
        "contract": fragment["contract"],
        "authority": fragment["authority"],
        "promotion_state": fragment["promotion_state"],
        "fragment_sha256": hashlib.sha256(fragment_bytes).hexdigest(),
        "candidate_count": candidate_count,
        "occurrence_count": occurrence_count,
        "all_witness_ids_accounted_for": occurrence_count == 80,
        "upstream_artifact_count": len(trusted["artifacts"]),
        "lock_sha256": hashlib.sha256(trusted["lock_bytes"]).hexdigest(),
        "ticket1_receipt_hash": trusted["lock"]["expected_receipt_hash"],
        "ticket1_receipt_file_sha256": trusted["lock"]["expected_receipt_file_sha256"],
    }


def compare_fixture_and_operational_bytes(
    fixture_bytes: bytes, operational_bytes: bytes
) -> None:
    if fixture_bytes != operational_bytes:
        raise CandidateValidationError("candidate fixture and operational output byte mismatch")


def compute_receipt_hash(receipt: dict[str, Any]) -> str:
    material = dict(receipt)
    material.pop("receipt_hash", None)
    return hashlib.sha256(_canonical_compact(material)).hexdigest()


def _minimal_proof_environment() -> dict[str, str]:
    return {
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "PATH": "/usr/bin:/bin",
        "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
    }


def _validate_proof_command(purpose: str, command: list[str], cwd: Path) -> None:
    python_prefix = [sys.executable, "-I", "-B"]
    allowed: list[str] | None = None
    if purpose == "toxic_collect":
        allowed = [
            *python_prefix,
            "-m",
            "pytest",
            "-p",
            "no:cacheprovider",
            "--collect-only",
            "-q",
            *PINNED_TOXIC_TEST_NODE_IDS,
        ]
    elif purpose == "toxic_run":
        allowed = [
            *python_prefix,
            "-m",
            "pytest",
            "-p",
            "no:cacheprovider",
            "-q",
            *PINNED_TOXIC_TEST_NODE_IDS,
        ]
    elif purpose == "builder":
        allowed = [
            *python_prefix,
            "tools/pass2/trusted_pass2_candidate_builder.py",
            OUTPUT2_RELATIVE.as_posix(),
        ]
    elif purpose == "git_head":
        allowed = ["/usr/bin/git", "rev-parse", "HEAD"]
    elif purpose == "git_status":
        allowed = [
            "/usr/bin/git",
            "status",
            "--porcelain=v1",
            "--",
            *ENGAIN_PROTECTED_FILES,
        ]
    elif purpose.startswith("git_show:"):
        relative = purpose.removeprefix("git_show:")
        if relative not in ENGAIN_PROTECTED_FILES:
            raise CandidateValidationError("git proof requested an unprotected path")
        allowed = ["/usr/bin/git", "show", f"{ENGAIN_BASELINE_COMMIT}:{relative}"]
    elif purpose == "workspace_git_head":
        allowed = ["/usr/bin/git", "rev-parse", "HEAD"]
    elif purpose == "workspace_git_status":
        allowed = [
            "/usr/bin/git",
            "status",
            "--porcelain=v1",
            "--",
            *WORKSPACE_PROTECTED_FILES,
        ]
    elif purpose.startswith("workspace_git_show:"):
        relative = purpose.removeprefix("workspace_git_show:")
        if relative not in WORKSPACE_PROTECTED_FILES:
            raise CandidateValidationError("workspace git proof requested an unprotected path")
        allowed = ["/usr/bin/git", "show", f"{BASELINE_COMMIT}:{relative}"]
    else:
        raise CandidateValidationError(f"unknown proof subprocess purpose: {purpose}")
    expected_cwd = ENGAIN_ROOT if purpose.startswith("git_") else resolve_repository_root()
    if cwd != expected_cwd or command != allowed:
        raise CandidateValidationError(f"proof subprocess command mismatch for {purpose}")


def _run_proof_command(
    command: list[str],
    *,
    cwd: Path,
    purpose: str,
    audit: list[dict[str, Any]] | None = None,
) -> subprocess.CompletedProcess[bytes]:
    _validate_proof_command(purpose, command, cwd)
    try:
        completed = subprocess.run(
            command,
            cwd=cwd,
            env=_minimal_proof_environment(),
            stdin=subprocess.DEVNULL,
            capture_output=True,
            check=False,
        )
    except OSError as exc:
        raise CandidateValidationError(f"proof command could not run: {exc}") from exc
    if audit is not None:
        audit.append(
            {
                "purpose": purpose,
                "command_sha256": hashlib.sha256(_canonical_compact(command)).hexdigest(),
                "returncode": completed.returncode,
            }
        )
    return completed


def _repository_tree_fingerprint(root: Path) -> dict[str, Any]:
    records: list[list[str]] = []
    for directory, names, files in os.walk(root, topdown=True, followlinks=False):
        directory_path = Path(directory)
        names[:] = sorted(
            name for name in names if not (directory_path == root and name == ".git")
        )
        for name in names:
            path = directory_path / name
            relative = path.relative_to(root).as_posix()
            metadata = path.lstat()
            if stat.S_ISLNK(metadata.st_mode):
                records.append(["symlink", relative, os.readlink(path)])
            else:
                records.append(["directory", relative, ""])
        for name in sorted(files):
            path = directory_path / name
            relative = path.relative_to(root).as_posix()
            metadata = path.lstat()
            if stat.S_ISLNK(metadata.st_mode):
                records.append(["symlink", relative, os.readlink(path)])
            elif stat.S_ISREG(metadata.st_mode):
                raw = _read_no_follow(root, tuple(Path(relative).parts))
                records.append(["file", relative, hashlib.sha256(raw).hexdigest()])
            else:
                records.append(["other", relative, str(stat.S_IFMT(metadata.st_mode))])
    canonical = _canonical_compact(records)
    return {
        "sha256": hashlib.sha256(canonical).hexdigest(),
        "entry_count": len(records),
    }


def run_toxic_test_suite(
    audit: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    root = resolve_repository_root()
    test_relative = Path("tests/pass2/test_pass2_candidate_fragment.py")
    before = _read_no_follow(root, test_relative.parts)
    repository_before = _repository_tree_fingerprint(root)
    collect_command = [
        sys.executable,
        "-I",
        "-B",
        "-m",
        "pytest",
        "-p",
        "no:cacheprovider",
        "--collect-only",
        "-q",
        *PINNED_TOXIC_TEST_NODE_IDS,
    ]
    collected = _run_proof_command(
        collect_command, cwd=root, purpose="toxic_collect", audit=audit
    )
    if collected.returncode != 0 or collected.stderr:
        raise CandidateValidationError("Ticket 2 pinned toxic-test collection failed")
    collected_node_ids = tuple(
        line.decode("utf-8")
        for line in collected.stdout.splitlines()
        if line.startswith(b"tests/pass2/test_pass2_candidate_fragment.py::")
    )
    if collected_node_ids != PINNED_TOXIC_TEST_NODE_IDS:
        raise CandidateValidationError("collected toxic-test node IDs differ from code-owned pin")

    command = [
        sys.executable,
        "-I",
        "-B",
        "-m",
        "pytest",
        "-p",
        "no:cacheprovider",
        "-q",
        *PINNED_TOXIC_TEST_NODE_IDS,
    ]
    completed = _run_proof_command(
        command, cwd=root, purpose="toxic_run", audit=audit
    )
    if completed.returncode != 0 or completed.stderr:
        raise CandidateValidationError("Ticket 2 pinned toxic-test execution did not pass cleanly")
    passed_matches = re.findall(rb"(\d+) passed", completed.stdout)
    if not passed_matches or int(passed_matches[-1]) != TOXIC_TESTS_EXPECTED:
        raise CandidateValidationError("Ticket 2 pinned toxic-test passed total is wrong")
    forbidden_outcomes = (b"failed", b"error", b"skipped", b"xfailed", b"xpassed")
    if any(token in completed.stdout.lower() for token in forbidden_outcomes):
        raise CandidateValidationError("Ticket 2 toxic-test run contains a non-pass outcome")
    after = _read_no_follow(root, test_relative.parts)
    if before != after:
        raise CandidateValidationError("Ticket 2 toxic-test file changed during execution")
    repository_after = _repository_tree_fingerprint(root)
    if repository_before != repository_after:
        raise CandidateValidationError("Ticket 2 toxic tests changed the repository tree")
    return {
        "pinned_node_ids": list(PINNED_TOXIC_TEST_NODE_IDS),
        "collected": len(collected_node_ids),
        "passed": TOXIC_TESTS_EXPECTED,
        "returncode": completed.returncode,
        "collection_stdout_sha256": hashlib.sha256(collected.stdout).hexdigest(),
        "stdout_sha256": hashlib.sha256(completed.stdout).hexdigest(),
        "stderr_sha256": hashlib.sha256(completed.stderr).hexdigest(),
        "test_file_sha256": hashlib.sha256(before).hexdigest(),
        "repository_tree_before": repository_before,
        "repository_tree_after": repository_after,
        "repository_tree_unchanged": True,
        "subprocess_isolation": {
            "environment_mode": "explicit_allowlist",
            "environment_keys": sorted(_minimal_proof_environment()),
            "python_flags": ["-I", "-B"],
            "cwd_import_precedence": False,
            "python_environment_ignored": True,
            "user_site_enabled": False,
            "stdin": "DEVNULL",
        },
    }


def _prove_builder_determinism(
    fixture_bytes: bytes, audit: list[dict[str, Any]] | None = None
) -> dict[str, Any]:
    root = resolve_repository_root()
    builder_relative = Path("tools/pass2/trusted_pass2_candidate_builder.py")
    output_relative = OUTPUT2_RELATIVE
    before = _read_no_follow(root, builder_relative.parts)
    hashes: list[str] = []
    command = [
        sys.executable,
        "-I",
        "-B",
        builder_relative.as_posix(),
        output_relative.as_posix(),
    ]
    for _ in range(2):
        completed = _run_proof_command(
            command, cwd=root, purpose="builder", audit=audit
        )
        if completed.returncode != 0 or completed.stderr:
            raise CandidateValidationError("deterministic builder proof execution failed")
        current = _read_no_follow(root, output_relative.parts)
        if current != fixture_bytes:
            raise CandidateValidationError("builder output differs from reviewed fixture")
        hashes.append(hashlib.sha256(current).hexdigest())
    after = _read_no_follow(root, builder_relative.parts)
    if before != after:
        raise CandidateValidationError("builder file changed during determinism proof")
    if len(set(hashes)) != 1:
        raise CandidateValidationError("repeated builder outputs are not byte-identical")
    return {
        "runs": 2,
        "byte_identical": True,
        "output_sha256": hashes[0],
        "builder_sha256": hashlib.sha256(before).hexdigest(),
    }


def _prove_legacy_unchanged(
    audit: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    head = _run_proof_command(
        ["/usr/bin/git", "rev-parse", "HEAD"],
        cwd=ENGAIN_ROOT,
        purpose="git_head",
        audit=audit,
    )
    if head.returncode != 0 or head.stdout.decode("ascii").strip() != ENGAIN_BASELINE_COMMIT:
        raise CandidateValidationError("protected legacy repository HEAD changed")
    status = _run_proof_command(
        ["/usr/bin/git", "status", "--porcelain=v1", "--", *ENGAIN_PROTECTED_FILES],
        cwd=ENGAIN_ROOT,
        purpose="git_status",
        audit=audit,
    )
    if status.returncode != 0 or status.stdout:
        raise CandidateValidationError("protected legacy files differ from their baseline commit")
    files: dict[str, str] = {}
    for relative in ENGAIN_PROTECTED_FILES:
        raw = _read_no_follow(ENGAIN_ROOT, Path(relative).parts)
        committed = _run_proof_command(
            ["/usr/bin/git", "show", f"{ENGAIN_BASELINE_COMMIT}:{relative}"],
            cwd=ENGAIN_ROOT,
            purpose=f"git_show:{relative}",
            audit=audit,
        )
        if committed.returncode != 0 or committed.stdout != raw:
            raise CandidateValidationError(f"protected legacy file changed: {relative}")
        files[relative] = hashlib.sha256(raw).hexdigest()
    return {
        "repository": os.fspath(ENGAIN_ROOT),
        "commit": ENGAIN_BASELINE_COMMIT,
        "unchanged": True,
        "files": files,
    }


def _prove_workspace_protected_files(
    audit: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    root = resolve_repository_root()
    head = _run_proof_command(
        ["/usr/bin/git", "rev-parse", "HEAD"],
        cwd=root,
        purpose="workspace_git_head",
        audit=audit,
    )
    if head.returncode != 0 or head.stdout.decode("ascii").strip() != BASELINE_COMMIT:
        raise CandidateValidationError("workspace baseline HEAD changed before Ticket 2 closure")
    status = _run_proof_command(
        [
            "/usr/bin/git",
            "status",
            "--porcelain=v1",
            "--",
            *WORKSPACE_PROTECTED_FILES,
        ],
        cwd=root,
        purpose="workspace_git_status",
        audit=audit,
    )
    if status.returncode != 0 or status.stdout:
        raise CandidateValidationError("workspace protected contract or lock changed")
    files: dict[str, str] = {}
    for relative in WORKSPACE_PROTECTED_FILES:
        raw = _read_no_follow(root, Path(relative).parts)
        committed = _run_proof_command(
            ["/usr/bin/git", "show", f"{BASELINE_COMMIT}:{relative}"],
            cwd=root,
            purpose=f"workspace_git_show:{relative}",
            audit=audit,
        )
        if committed.returncode != 0 or committed.stdout != raw:
            raise CandidateValidationError(f"workspace protected file changed: {relative}")
        files[relative] = hashlib.sha256(raw).hexdigest()
    return {
        "repository": os.fspath(root),
        "commit": BASELINE_COMMIT,
        "unchanged": True,
        "files": files,
    }


def _prove_no_forbidden_integration() -> dict[str, Any]:
    root = resolve_repository_root()
    implementation_paths = (
        Path("tools/pass2/trusted_pass2_candidate_builder.py"),
        Path("tools/pass2/validate_pass2_candidate_fragment.py"),
        Path("tests/pass2/test_pass2_candidate_fragment.py"),
    )
    imported: set[str] = set()
    imported_by_path: dict[str, set[str]] = {}
    inspected: dict[str, str] = {}
    subprocess_call_sites: list[str] = []
    dynamic_execution_call_sites: list[str] = []
    fixed_test_loader_call_sites: list[str] = []
    filesystem_write_call_sites: list[str] = []
    aliased_execution_routes: list[str] = []
    trusted_test_import_root_sites: list[str] = []
    import_statement_sha256: dict[str, str] = {}
    root_derivation_ast: list[str] = []
    subprocess_attribute_references: list[str] = []
    expected_imports = {
        "tools/pass2/trusted_pass2_candidate_builder.py": {
            "__future__", "argparse", "collections", "hashlib", "json", "math",
            "os", "pathlib", "stat", "sys", "typing",
        },
        "tools/pass2/validate_pass2_candidate_fragment.py": {
            "__future__", "argparse", "ast", "hashlib", "json", "math", "os",
            "pathlib", "re", "stat", "subprocess", "sys", "typing",
        },
        "tests/pass2/test_pass2_candidate_fragment.py": {
            "__future__", "ast", "copy", "hashlib", "json", "os", "pathlib",
            "pytest", "sys", "tools.pass2", "typing",
        },
    }
    expected_import_statement_sha256 = {
        "tools/pass2/trusted_pass2_candidate_builder.py": "71bceb9610cfd56fb273b44e54555e0b2649b8c867a5dcd274f7345242c7b53d",
        "tools/pass2/validate_pass2_candidate_fragment.py": "a11b3445c6e92399cad4fa268933f065f0ab91194175357768b55fd9469a77be",
        "tests/pass2/test_pass2_candidate_fragment.py": "6e3b1134fc605dfcae4b72e9a6cf50bbcfab45b61045669a954147ef2ada56d3",
    }
    expected_root_derivation = (
        "Subscript(value=Attribute(value=Call(func=Attribute(value=Call("
        "func=Name(id='Path', ctx=Load()), args=[Name(id='__file__', ctx=Load())]), "
        "attr='resolve', ctx=Load())), attr='parents', ctx=Load()), "
        "slice=Constant(value=2), ctx=Load())"
    )
    for relative in implementation_paths:
        raw = _read_no_follow(root, relative.parts)
        inspected[relative.as_posix()] = hashlib.sha256(raw).hexdigest()
        source = raw.decode("utf-8")
        tree = ast.parse(source)
        import_rows: list[Any] = []
        for imported_node in sorted(
            (node for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))),
            key=lambda node: (node.lineno, node.col_offset),
        ):
            if isinstance(imported_node, ast.Import):
                import_rows.append(
                    ["import", [[alias.name, alias.asname] for alias in imported_node.names]]
                )
            else:
                import_rows.append(
                    [
                        "from",
                        imported_node.module,
                        imported_node.level,
                        [[alias.name, alias.asname] for alias in imported_node.names],
                    ]
                )
        import_statement_sha256[relative.as_posix()] = hashlib.sha256(
            _canonical_compact(import_rows)
        ).hexdigest()
        if relative.as_posix() == "tests/pass2/test_pass2_candidate_fragment.py":
            for statement in tree.body:
                if isinstance(statement, ast.Assign) and any(
                    isinstance(target, ast.Name) and target.id == "ROOT"
                    for target in statement.targets
                ):
                    root_derivation_ast.append(
                        ast.dump(statement.value, include_attributes=False)
                    )
        path_imports: set[str] = set()
        imported_by_path[relative.as_posix()] = path_imports
        parents: dict[ast.AST, ast.AST] = {
            child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)
        }

        def attribute_chain(value: ast.AST) -> str:
            if isinstance(value, ast.Name):
                return value.id
            if isinstance(value, ast.Attribute):
                owner = attribute_chain(value.value)
                return f"{owner}.{value.attr}" if owner else value.attr
            return ""

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = {alias.name for alias in node.names}
                imported.update(names)
                path_imports.update(names)
                for alias in node.names:
                    if alias.asname is not None:
                        aliased_execution_routes.append(
                            f"{relative.as_posix()}:{node.lineno}:import:{alias.name} as {alias.asname}"
                        )
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module)
                path_imports.add(node.module)
                for alias in node.names:
                    permitted_test_alias = (
                        relative.as_posix() == "tests/pass2/test_pass2_candidate_fragment.py"
                        and node.module == "tools.pass2"
                        and (alias.name, alias.asname)
                        in {
                            ("trusted_pass2_candidate_builder", "builder_module"),
                            ("validate_pass2_candidate_fragment", "validator_module"),
                        }
                    )
                    if alias.asname is not None and not permitted_test_alias:
                        aliased_execution_routes.append(
                            f"{relative.as_posix()}:{node.lineno}:from:{node.module}.{alias.name} as {alias.asname}"
                        )
            elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                value = node.value
                if value is not None:
                    chain = ""
                    if isinstance(value, ast.Name):
                        chain = value.id
                    elif isinstance(value, ast.Attribute):
                        pieces: list[str] = []
                        current: ast.AST = value
                        while isinstance(current, ast.Attribute):
                            pieces.append(current.attr)
                            current = current.value
                        if isinstance(current, ast.Name):
                            pieces.append(current.id)
                        chain = ".".join(reversed(pieces))
                    if chain in {"eval", "exec", "__import__"} or chain.startswith(
                        ("subprocess.", "importlib.", "runpy.")
                    ):
                        aliased_execution_routes.append(
                            f"{relative.as_posix()}:{node.lineno}:assignment:{chain}"
                        )
            elif isinstance(node, ast.Call):
                function_name = "<module>"
                parent: ast.AST | None = node
                while parent in parents:
                    parent = parents[parent]
                    if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        function_name = parent.name
                        break
                call_name = attribute_chain(node.func)
                site = f"{relative.as_posix()}:{node.lineno}:{function_name}:{call_name}"
                if call_name == "subprocess.run":
                    subprocess_call_sites.append(site)
                if call_name in {
                    "eval",
                    "exec",
                    "compile",
                    "__import__",
                    "getattr",
                    "setattr",
                    "globals",
                    "locals",
                    "vars",
                    "runpy.run_path",
                    "runpy.run_module",
                    "importlib.util.spec_from_file_location",
                    "importlib.util.module_from_spec",
                    "spec.loader.exec_module",
                }:
                    dynamic_execution_call_sites.append(site)
                if call_name.startswith("subprocess.") and call_name != "subprocess.run":
                    dynamic_execution_call_sites.append(site)
                if call_name in {
                    "os.system",
                    "os.popen",
                    "os.fork",
                    "os.forkpty",
                    "os.posix_spawn",
                    "os.posix_spawnp",
                    "os.startfile",
                } or call_name.startswith(("os.exec", "os.spawn")):
                    dynamic_execution_call_sites.append(site)
                if call_name == "_load":
                    fixed_test_loader_call_sites.append(site)
                if call_name == "sys.path.insert":
                    trusted_shape = (
                        relative.as_posix() == "tests/pass2/test_pass2_candidate_fragment.py"
                        and function_name == "<module>"
                        and len(node.args) == 2
                        and isinstance(node.args[0], ast.Constant)
                        and node.args[0].value == 0
                        and isinstance(node.args[1], ast.Call)
                        and isinstance(node.args[1].func, ast.Name)
                        and node.args[1].func.id == "str"
                        and len(node.args[1].args) == 1
                        and isinstance(node.args[1].args[0], ast.Name)
                        and node.args[1].args[0].id == "ROOT"
                    )
                    if not trusted_shape:
                        raise CandidateValidationError("test import-root insertion shape is not trusted")
                    trusted_test_import_root_sites.append(site)
                if call_name.split(".")[-1] in {
                    "write",
                    "write_bytes",
                    "write_text",
                    "replace",
                    "mkdir",
                    "unlink",
                    "symlink_to",
                    "open",
                }:
                    filesystem_write_call_sites.append(site)
            elif isinstance(node, ast.Attribute):
                chain = attribute_chain(node)
                if chain.startswith("subprocess."):
                    function_name = "<module>"
                    parent: ast.AST | None = node
                    while parent in parents:
                        parent = parents[parent]
                        if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef)):
                            function_name = parent.name
                            break
                    subprocess_attribute_references.append(
                        f"{relative.as_posix()}:{node.lineno}:{function_name}:{chain}"
                    )
    forbidden_import_fragments = {
        "pass3",
        "engain",
        "godot",
        "socket",
        "http",
        "osp",
    }
    if imported_by_path != expected_imports:
        raise CandidateValidationError("module import sets differ from exact code-owned policy")
    if import_statement_sha256 != expected_import_statement_sha256:
        raise CandidateValidationError("exact import statements differ from code-owned policy")
    if root_derivation_ast != [expected_root_derivation]:
        raise CandidateValidationError("test ROOT is not derived exactly once from test __file__")
    if aliased_execution_routes:
        raise CandidateValidationError("aliased import or execution route detected")
    if any(
        fragment in module.lower()
        for module in imported
        for fragment in forbidden_import_fragments
    ):
        raise CandidateValidationError("implementation imports a forbidden integration surface")
    expected_subprocess_site_suffix = ":_run_proof_command:subprocess.run"
    if len(subprocess_call_sites) != 1 or not subprocess_call_sites[0].endswith(
        expected_subprocess_site_suffix
    ):
        raise CandidateValidationError("subprocess call sites differ from the single guarded runner")
    expected_subprocess_attributes = {
        ":_run_proof_command:subprocess.CompletedProcess",
        ":_run_proof_command:subprocess.run",
        ":_run_proof_command:subprocess.DEVNULL",
    }
    observed_subprocess_attributes = {
        ":" + site.split(":", 3)[2] + ":" + site.split(":", 3)[3]
        for site in subprocess_attribute_references
    }
    if (
        len(subprocess_attribute_references) != 3
        or observed_subprocess_attributes != expected_subprocess_attributes
    ):
        raise CandidateValidationError("subprocess capability references differ from exact policy")
    if dynamic_execution_call_sites or fixed_test_loader_call_sites:
        raise CandidateValidationError("dynamic execution or runtime file loader detected")
    if len(trusted_test_import_root_sites) != 1:
        raise CandidateValidationError("trusted test import root must be inserted exactly once")
    return {
        "inspected_implementation_sha256": inspected,
        "observed_imports": sorted(imported),
        "import_statement_sha256": import_statement_sha256,
        "root_derivation_ast": root_derivation_ast,
        "subprocess_call_sites": subprocess_call_sites,
        "subprocess_attribute_references": subprocess_attribute_references,
        "dynamic_execution_call_sites": dynamic_execution_call_sites,
        "fixed_test_loader_call_sites": fixed_test_loader_call_sites,
        "aliased_execution_routes": aliased_execution_routes,
        "dynamic_execution_policy": "forbidden; tests use exact code-owned static imports",
        "trusted_test_import_root_sites": trusted_test_import_root_sites,
        "trusted_test_import_root_policy": "ROOT is derived from test __file__; cwd is not used",
        "filesystem_write_call_sites": filesystem_write_call_sites,
        "forbidden_import_fragments": sorted(forbidden_import_fragments),
        "allowed_subprocess_purposes": [
            "builder",
            "git_head",
            "git_show:<protected-file>",
            "git_status",
            "toxic_collect",
            "toxic_run",
            "workspace_git_head",
            "workspace_git_show:<protected-file>",
            "workspace_git_status",
        ],
        "authorized_write_targets": [
            OUTPUT2_RELATIVE.as_posix(),
            RECEIPT2_RELATIVE.as_posix(),
        ],
        "ephemeral_write_scopes": [
            "pytest tmp_path fixtures outside repository",
            "atomic sibling temporary files for authorized targets",
        ],
        "pytest_cache_provider_enabled": False,
        "protected_pass3_access": "read-and-hash plus git status/show only; never imported or executed",
        "findings": 0,
        "PASS3_CONSUMPTION": False,
        "RUNTIME_ACTIVITY": False,
        "CANON_ACTIVITY": False,
    }


def _current_ticket2_artifacts() -> dict[str, dict[str, str]]:
    root = resolve_repository_root()
    paths = {
        "builder": Path("tools/pass2/trusted_pass2_candidate_builder.py"),
        "validator": Path("tools/pass2/validate_pass2_candidate_fragment.py"),
        "toxic_tests": Path("tests/pass2/test_pass2_candidate_fragment.py"),
    }
    return {
        name: {
            "path": relative.as_posix(),
            "sha256": hashlib.sha256(_read_no_follow(root, relative.parts)).hexdigest(),
        }
        for name, relative in paths.items()
    }


def build_validation_receipt() -> dict[str, Any]:
    root = resolve_repository_root()
    fixture_bytes = load_fixed_trusted_file(
        root / FIXTURE2_RELATIVE, "fixed Ticket 2 fixture"
    )
    operational_bytes = load_fixed_trusted_file(
        root / OUTPUT2_RELATIVE, "fixed Ticket 2 operational output"
    )
    fixture_result = validate_candidate_fragment_bytes(fixture_bytes)
    operational_result = validate_candidate_fragment_bytes(operational_bytes)
    if fixture_result != operational_result:
        raise CandidateValidationError("fixture and operational validation results differ")
    compare_fixture_and_operational_bytes(fixture_bytes, operational_bytes)
    subprocess_audit: list[dict[str, Any]] = []
    builder_proof = _prove_builder_determinism(fixture_bytes, subprocess_audit)
    current_operational = load_fixed_trusted_file(
        resolve_repository_root() / OUTPUT2_RELATIVE, "Ticket 2 operational output"
    )
    compare_fixture_and_operational_bytes(fixture_bytes, current_operational)
    toxic_evidence = run_toxic_test_suite(subprocess_audit)
    legacy_proof = _prove_legacy_unchanged(subprocess_audit)
    workspace_proof = _prove_workspace_protected_files(subprocess_audit)
    safety = _prove_no_forbidden_integration()
    trusted = _load_trusted_state()
    all_tests_passed = (
        toxic_evidence["collected"] == TOXIC_TESTS_EXPECTED
        and toxic_evidence["passed"] == TOXIC_TESTS_EXPECTED
        and toxic_evidence["returncode"] == 0
    )
    if not all_tests_passed:
        raise CandidateValidationError("receipt cannot be issued without observed toxic-test PASS")
    acceptance = {
        "BUILDER_DETERMINISTIC": builder_proof["runs"] == 2,
        "REPEATED_RUN_BYTES_IDENTICAL": builder_proof["byte_identical"],
        "ALL_80_WITNESSES_ACCOUNTED_FOR": fixture_result[
            "all_witness_ids_accounted_for"
        ],
        "UNKNOWN_CANDIDATES_PRESERVED": all_tests_passed,
        "CONFIDENCE_INTEGER_BASIS_POINTS": all_tests_passed,
        "ALL_CITATIONS_REPLAY_VALID": fixture_result[
            "all_witness_ids_accounted_for"
        ],
        "CANDIDATE_IDS_RECOMPUTE": all_tests_passed,
        "FABRICATED_IDS_REJECTED": all_tests_passed,
        "DUPLICATE_CITATIONS_REJECTED": all_tests_passed,
        "CROSS_SURFACE_GROUPING_REJECTED": all_tests_passed,
        "OMITTED_WITNESSES_REJECTED": all_tests_passed,
        "AUTHORITY_CLAIMS_REJECTED": all_tests_passed,
        "COLLISION_BRANCH_REJECTED": all_tests_passed,
        "UPSTREAM_CHAIN_REVALIDATED": fixture_result["upstream_artifact_count"] == 8,
        "LEGACY_ENGAIN_FILES_UNCHANGED": (
            legacy_proof["unchanged"] and workspace_proof["unchanged"]
        ),
        "PASS3_CONSUMPTION": safety["PASS3_CONSUMPTION"],
        "RUNTIME_ACTIVITY": safety["RUNTIME_ACTIVITY"],
        "CANON_ACTIVITY": safety["CANON_ACTIVITY"],
    }
    positive_keys = set(acceptance) - {
        "PASS3_CONSUMPTION",
        "RUNTIME_ACTIVITY",
        "CANON_ACTIVITY",
    }
    if not all(acceptance[key] is True for key in positive_keys):
        raise CandidateValidationError("one or more positive acceptance proofs did not pass")
    if any(acceptance[key] is not False for key in set(acceptance) - positive_keys):
        raise CandidateValidationError("one or more forbidden activity flags became true")
    receipt: dict[str, Any] = {
        "receipt_contract": "mettaext.pass2_validation_receipt.v0.1",
        "ticket": "mettaext-pass2-candidate-fragment-v0.1",
        "authority": "validation_evidence",
        "promotion_state": "proposal_only",
        "baseline_git_commit": BASELINE_COMMIT,
        "lock_sha256": hashlib.sha256(trusted["lock_bytes"]).hexdigest(),
        "ticket1_receipt": {
            "receipt_contract": trusted["receipt"]["receipt_contract"],
            "receipt_hash": trusted["lock"]["expected_receipt_hash"],
            "receipt_file_sha256": trusted["lock"]["expected_receipt_file_sha256"],
        },
        "upstream_artifacts": {
            name: {"path": metadata["path"], "sha256": metadata["sha256"]}
            for name, metadata in trusted["receipt"]["pinned_artifacts"].items()
        },
        "ticket2_artifacts": _current_ticket2_artifacts(),
        "candidate_fixture_sha256": hashlib.sha256(fixture_bytes).hexdigest(),
        "operational_candidate_sha256": hashlib.sha256(current_operational).hexdigest(),
        "candidate_count": fixture_result["candidate_count"],
        "occurrence_count": fixture_result["occurrence_count"],
        "all_witness_ids_accounted_for": fixture_result[
            "all_witness_ids_accounted_for"
        ],
        "builder_determinism": builder_proof,
        "toxic_tests": toxic_evidence,
        "protected_legacy": legacy_proof,
        "protected_workspace": workspace_proof,
        "forbidden_activity_proof": safety,
        "proof_subprocesses": subprocess_audit,
        "acceptance": acceptance,
    }
    receipt["receipt_hash"] = compute_receipt_hash(receipt)
    return receipt


def _write_receipt_only(data: bytes) -> Path:
    root = resolve_repository_root()
    output = root / RECEIPT2_RELATIVE
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    opened: list[int] = []
    temp_name = f".{output.name}.tmp.{os.getpid()}"
    temp_created = False
    try:
        current = os.open(os.fspath(root), directory_flags)
        opened.append(current)
        for component in RECEIPT2_RELATIVE.parts[:-1]:
            try:
                os.mkdir(component, mode=0o755, dir_fd=current)
            except FileExistsError:
                pass
            current = os.open(component, directory_flags, dir_fd=current)
            opened.append(current)
        try:
            existing = os.stat(output.name, dir_fd=current, follow_symlinks=False)
        except FileNotFoundError:
            existing = None
        if existing is not None and not stat.S_ISREG(existing.st_mode):
            raise CandidateValidationError("validation receipt destination is not a regular file")
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
        temp_fd = os.open(temp_name, flags, 0o644, dir_fd=current)
        opened.append(temp_fd)
        temp_created = True
        view = memoryview(data)
        while view:
            written = os.write(temp_fd, view)
            if written <= 0:
                raise OSError("validation receipt write made no progress")
            view = view[written:]
        os.fsync(temp_fd)
        os.close(temp_fd)
        opened.remove(temp_fd)
        os.replace(temp_name, output.name, src_dir_fd=current, dst_dir_fd=current)
        temp_created = False
        os.fsync(current)
    except CandidateValidationError:
        raise
    except (OSError, TypeError, ValueError) as exc:
        raise CandidateValidationError(f"cannot write fixed validation receipt: {exc}") from exc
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
            raise CandidateValidationError(f"validation receipt cleanup failed: {cleanup_error}")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    receipt = build_validation_receipt()
    receipt_data = (
        json.dumps(receipt, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False)
        + "\n"
    ).encode("utf-8")
    path = _write_receipt_only(receipt_data)
    print("VALID=true")
    print(f"CANDIDATE_COUNT={receipt['candidate_count']}")
    print(f"OCCURRENCE_COUNT={receipt['occurrence_count']}")
    print(f"RECEIPT={path}")
    print(f"RECEIPT_HASH={receipt['receipt_hash']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
