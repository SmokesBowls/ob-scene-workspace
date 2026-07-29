from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import os
import socket
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
BUILDER_PATH = ROOT / "gates" / "build_mettaext_scene_source_witness_v0_1.py"
VALIDATOR_PATH = ROOT / "gates" / "validate_mettaext_scene_source_witness_v0_1.py"
SCHEMA_PATH = (
    ROOT
    / "contracts"
    / "mettaext-scene-source-witness-v0.1"
    / "mettaext.scene_source_witness.v0.1.schema.json"
)
PINNED_SOURCE_ROOT = Path("/mnt/data-drive/test vault")
PINNED_SOURCE = PINNED_SOURCE_ROOT / "book 01/chapter 001/scene_01/scene_01.md"
PINNED_FRAGMENT = (
    ROOT
    / "fixtures"
    / "mettaext-scene-source-witness-v0.1"
    / "scene_01.source-witness.json"
)


def _load(path: Path, name: str):
    assert path.is_file(), f"Ticket 1 implementation is missing: {path}"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@lru_cache(maxsize=1)
def builder():
    return _load(BUILDER_PATH, "ticket1_builder")


@lru_cache(maxsize=1)
def validator():
    return _load(VALIDATOR_PATH, "ticket1_validator")


def write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def build_sample(tmp_path: Path, text: str = "Kael saw Elian. Elian followed Kael.\n"):
    source_root = tmp_path / "vault"
    source = source_root / "book 01/chapter 001/scene_01/scene_01.md"
    source.parent.mkdir(parents=True)
    source.write_text(text, encoding="utf-8")
    fragment = builder().build_fragment(source, source_root)
    return source_root, source, fragment


def validate_dict(tmp_path: Path, source_root: Path, source: Path, fragment: dict):
    fragment_path = tmp_path / "fragment.json"
    write_json(fragment_path, fragment)
    return validator().validate_fragment(
        fragment_path=fragment_path,
        source_path=source,
        source_root=source_root,
        schema_path=SCHEMA_PATH,
    )


def test_ticket1_implementation_paths_begin_red():
    assert BUILDER_PATH.is_file()
    assert VALIDATOR_PATH.is_file()
    assert SCHEMA_PATH.is_file()


def test_identical_source_bytes_produce_identical_fragment_bytes_and_order(tmp_path: Path):
    source_root, source, first = build_sample(tmp_path)
    second = builder().build_fragment(source, source_root)

    first_bytes = builder().build_fragment_bytes(source, source_root)
    second_bytes = builder().build_fragment_bytes(source, source_root)

    assert first == second
    assert first_bytes == second_bytes
    assert first_bytes.endswith(b"\n")
    assert [w["witness_id"] for w in first["witnesses"]] == [
        w["witness_id"] for w in second["witnesses"]
    ]
    assert [w["source_span"]["byte_start"] for w in first["witnesses"]] == sorted(
        w["source_span"]["byte_start"] for w in first["witnesses"]
    )


def test_unknown_names_are_witnessed_without_world_rules(tmp_path: Path):
    source_root, _, fragment = build_sample(tmp_path, "Kael met Xyraleth.\n")
    surfaces = [w["surface"] for w in fragment["witnesses"]]

    assert "Kael" in surfaces
    assert "Xyraleth" in surfaces
    assert fragment["authority"] == "structured_witness"
    assert fragment["promotion_state"] == "evidence_only"
    assert "world_rules" not in BUILDER_PATH.read_text(encoding="utf-8").lower()


def test_duplicate_surface_forms_remain_separate_occurrences(tmp_path: Path):
    _, _, fragment = build_sample(tmp_path, "Elian watched Elian leave.\n")
    occurrences = [w for w in fragment["witnesses"] if w["surface"] == "Elian"]

    assert len(occurrences) == 2
    assert occurrences[0]["witness_id"] != occurrences[1]["witness_id"]
    assert occurrences[0]["source_span"] != occurrences[1]["source_span"]


def test_every_span_reconstructs_exact_surface_from_text_and_bytes(tmp_path: Path):
    _, source, fragment = build_sample(tmp_path, "Élan watched Elder’s staff. Kael waited.\n")
    raw = source.read_bytes()
    text = raw.decode("utf-8")

    for witness in fragment["witnesses"]:
        span = witness["source_span"]
        assert text[span["char_start"] : span["char_end"]] == witness["surface"]
        assert raw[span["byte_start"] : span["byte_end"]].decode("utf-8") == witness["surface"]


def test_gate_accepts_generated_fragment_for_pinned_scene(tmp_path: Path):
    fragment = builder().build_fragment(PINNED_SOURCE, PINNED_SOURCE_ROOT)
    result = validate_dict(tmp_path, PINNED_SOURCE_ROOT, PINNED_SOURCE, fragment)

    assert result["valid"] is True
    assert result["witness_count"] == len(fragment["witnesses"])
    assert result["source_sha256"] == "b649ece73f9ad052102d82d3fc54591b6fc1ec8c40b1c1dec5d510c86af49529"


def test_modified_source_bytes_invalidate_binding(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    source.write_text("Kael saw Elian. Elian followed Kael!\n", encoding="utf-8")

    with pytest.raises(validator().WitnessValidationError, match="source SHA-256"):
        validate_dict(tmp_path, source_root, source, fragment)


@pytest.mark.parametrize(
    "mutation, message",
    [
        (lambda f: f.update(witnesses=[]), "witness"),
        (lambda f: f["witnesses"][0]["source_span"].update(byte_start=-1), "schema"),
        (lambda f: f["witnesses"][0]["source_span"].update(byte_end=999999), "range"),
        (lambda f: f["witnesses"][0].update(surface="Fabricated"), "surface"),
    ],
)
def test_gate_rejects_empty_malformed_out_of_range_or_fabricated_spans(
    tmp_path: Path, mutation, message: str
):
    source_root, source, fragment = build_sample(tmp_path)
    mutation(fragment)

    with pytest.raises(validator().WitnessValidationError, match=message):
        validate_dict(tmp_path, source_root, source, fragment)


def test_gate_rejects_overlapping_spans(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment["witnesses"][1]["source_span"] = copy.deepcopy(
        fragment["witnesses"][0]["source_span"]
    )
    fragment["witnesses"][1]["surface"] = fragment["witnesses"][0]["surface"]

    with pytest.raises(validator().WitnessValidationError, match="overlap"):
        validate_dict(tmp_path, source_root, source, fragment)


def test_gate_rejects_duplicate_witness_ids(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment["witnesses"][1]["witness_id"] = fragment["witnesses"][0]["witness_id"]

    with pytest.raises(validator().WitnessValidationError, match="duplicate witness_id"):
        validate_dict(tmp_path, source_root, source, fragment)


@pytest.mark.parametrize(
    "forbidden_key, forbidden_value",
    [
        ("presence", "present"),
        ("accepted", True),
        ("runtime_admission", "admitted"),
        ("canon", True),
        ("execution", "authorized"),
        ("osp_emitted", True),
        ("rendering", "ready"),
    ],
)
def test_gate_rejects_forbidden_authority_claims(
    tmp_path: Path, forbidden_key: str, forbidden_value
):
    source_root, source, fragment = build_sample(tmp_path)
    fragment["witnesses"][0][forbidden_key] = forbidden_value

    with pytest.raises(validator().WitnessValidationError, match="forbidden authority claim"):
        validate_dict(tmp_path, source_root, source, fragment)


def test_gate_rejects_non_evidence_promotion_state(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment["promotion_state"] = "accepted"

    with pytest.raises(validator().WitnessValidationError, match="forbidden authority claim"):
        validate_dict(tmp_path, source_root, source, fragment)


def test_producer_exposes_no_filesystem_output_api():
    module = builder()
    source = BUILDER_PATH.read_text(encoding="utf-8")

    assert not hasattr(module, "write_fragment")
    assert "--output" not in source
    assert "os.replace" not in source
    assert ".write_bytes(" not in source
    assert ".write_text(" not in source


def test_cli_emits_exact_fragment_to_stdout_without_creating_files(tmp_path: Path):
    source_root, source, _ = build_sample(tmp_path)
    before = sorted(path.relative_to(tmp_path) for path in tmp_path.rglob("*"))

    completed = subprocess.run(
        [
            sys.executable,
            str(BUILDER_PATH),
            str(source),
            "--source-root",
            str(source_root),
        ],
        cwd=tmp_path,
        check=True,
        capture_output=True,
    )

    assert completed.stdout == builder().build_fragment_bytes(source, source_root)
    assert completed.stderr == b""
    assert sorted(path.relative_to(tmp_path) for path in tmp_path.rglob("*")) == before


def test_cli_rejects_output_path_argument_without_creating_target(tmp_path: Path):
    source_root, source, _ = build_sample(tmp_path)
    source_before = source.read_bytes()
    forbidden_output = source_root / "injected.json"

    completed = subprocess.run(
        [
            sys.executable,
            str(BUILDER_PATH),
            str(source),
            "--source-root",
            str(source_root),
            "--output",
            str(forbidden_output),
        ],
        cwd=tmp_path,
        capture_output=True,
    )

    assert completed.returncode != 0
    assert not forbidden_output.exists()
    assert source.read_bytes() == source_before


def test_source_must_be_inside_declared_source_root(tmp_path: Path):
    source_root = tmp_path / "vault"
    source_root.mkdir()
    outside = tmp_path / "outside.md"
    outside.write_text("Kael waited.\n", encoding="utf-8")

    with pytest.raises(builder().WitnessBuildError, match="outside declared source root"):
        builder().build_fragment(outside, source_root)


def test_empty_source_and_invalid_utf8_fail_closed(tmp_path: Path):
    source_root = tmp_path / "vault"
    source_root.mkdir()
    empty = source_root / "empty.md"
    empty.write_bytes(b"")
    invalid = source_root / "invalid.md"
    invalid.write_bytes(b"Kael\xff")

    with pytest.raises(builder().WitnessBuildError, match="empty"):
        builder().build_fragment(empty, source_root)
    with pytest.raises(builder().WitnessBuildError, match="UTF-8"):
        builder().build_fragment(invalid, source_root)


def test_gate_rejects_declared_source_path_mismatch(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment["source"]["vault_relative_path"] = "book 99/other.md"

    with pytest.raises(validator().WitnessValidationError, match="source path"):
        validate_dict(tmp_path, source_root, source, fragment)


def test_committed_pinned_fragment_is_exact_builder_output_and_gate_validates_it():
    expected = builder().build_fragment_bytes(PINNED_SOURCE, PINNED_SOURCE_ROOT)

    assert PINNED_FRAGMENT.is_file()
    assert PINNED_FRAGMENT.read_bytes() == expected
    result = validator().validate_fragment(
        fragment_path=PINNED_FRAGMENT,
        source_path=PINNED_SOURCE,
        source_root=PINNED_SOURCE_ROOT,
        schema_path=SCHEMA_PATH,
    )
    assert result["valid"] is True


def test_gate_hashes_the_same_fragment_bytes_it_parses(tmp_path: Path, monkeypatch):
    source_root, source, fragment = build_sample(tmp_path)
    fragment_path = tmp_path / "fragment.json"
    write_json(fragment_path, fragment)
    original_bytes = fragment_path.read_bytes()
    original_read_bytes = Path.read_bytes
    fragment_read_count = 0

    def mutate_after_read(path: Path, *args, **kwargs):
        nonlocal fragment_read_count
        raw = original_read_bytes(path, *args, **kwargs)
        if path == fragment_path:
            fragment_read_count += 1
            path.write_bytes(original_bytes + b" ")
        return raw

    monkeypatch.setattr(Path, "read_bytes", mutate_after_read)
    result = validator().validate_fragment(
        fragment_path=fragment_path,
        source_path=source,
        source_root=source_root,
        schema_path=SCHEMA_PATH,
    )

    assert fragment_read_count == 1
    assert original_read_bytes(fragment_path) == original_bytes + b" "
    assert result["fragment_sha256"] == hashlib.sha256(original_bytes).hexdigest()


def test_gate_rejects_duplicate_keys_nonfinite_numbers_wrong_roots_and_bool_spans(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment_path = tmp_path / "fragment.json"

    toxic_payloads = [
        b'{"promotion_state":"evidence_only","promotion_state":"evidence_only"}',
        b'{"promotion_state":"evidence_only","value":NaN}',
        b'[]',
    ]
    for payload in toxic_payloads:
        fragment_path.write_bytes(payload)
        with pytest.raises(validator().WitnessValidationError):
            validator().validate_fragment(
                fragment_path=fragment_path,
                source_path=source,
                source_root=source_root,
                schema_path=SCHEMA_PATH,
            )

    fragment["witnesses"][0]["source_span"]["byte_start"] = True
    write_json(fragment_path, fragment)
    with pytest.raises(validator().WitnessValidationError, match="schema"):
        validator().validate_fragment(
            fragment_path=fragment_path,
            source_path=source,
            source_root=source_root,
            schema_path=SCHEMA_PATH,
        )


def test_gate_rejects_pathologically_deep_json_without_uncaught_recursion(tmp_path: Path):
    source_root, source, _ = build_sample(tmp_path)
    fragment_path = tmp_path / "fragment.json"
    fragment_path.write_text(
        '{"promotion_state":"evidence_only","x":' + '{"x":' * 2000 + "0" + "}" * 2000 + "}",
        encoding="utf-8",
    )

    with pytest.raises(validator().WitnessValidationError):
        validator().validate_fragment(
            fragment_path=fragment_path,
            source_path=source,
            source_root=source_root,
            schema_path=SCHEMA_PATH,
        )


def _test_witness_id(source_sha256: str, byte_start: int, byte_end: int, surface: str) -> str:
    material = f"{source_sha256}\0{byte_start}\0{byte_end}\0{surface}".encode("utf-8")
    return "witness.surface_candidate." + hashlib.sha256(material).hexdigest()[:24]


def test_gate_rejects_incomplete_or_non_extractor_witness_sets(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path, "Kael saw Elian.\n")
    fragment["witnesses"].pop()
    fragment["extraction"]["witness_count"] = len(fragment["witnesses"])
    with pytest.raises(validator().WitnessValidationError, match="extractor"):
        validate_dict(tmp_path, source_root, source, fragment)

    fragment = builder().build_fragment(source, source_root)
    raw = source.read_bytes()
    text = raw.decode("utf-8")
    char_start = text.index("saw")
    char_end = char_start + 3
    byte_start = len(text[:char_start].encode("utf-8"))
    byte_end = len(text[:char_end].encode("utf-8"))
    replacement = {
        "witness_id": _test_witness_id(fragment["source"]["sha256"], byte_start, byte_end, "saw"),
        "kind": "surface_candidate",
        "surface": "saw",
        "source_span": {
            "byte_start": byte_start,
            "byte_end": byte_end,
            "char_start": char_start,
            "char_end": char_end,
            "line": 1,
            "column_start": char_start + 1,
            "column_end": char_end + 1,
        },
    }
    fragment["witnesses"][1] = replacement
    with pytest.raises(validator().WitnessValidationError, match="extractor"):
        validate_dict(tmp_path, source_root, source, fragment)


def test_gate_rejects_byte_and_character_spans_from_different_duplicate_occurrences(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path, "Kael xx Kael.\n")
    second_span = fragment["witnesses"][1]["source_span"]
    first_span = fragment["witnesses"][0]["source_span"]
    first_span["char_start"] = second_span["char_start"]
    first_span["char_end"] = second_span["char_end"]
    first_span["line"] = second_span["line"]
    first_span["column_start"] = second_span["column_start"]
    first_span["column_end"] = second_span["column_end"]

    with pytest.raises(validator().WitnessValidationError, match="same source occurrence"):
        validate_dict(tmp_path, source_root, source, fragment)


def test_gate_rejects_recomputed_but_wrong_witness_id(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment["witnesses"][0]["witness_id"] = "witness.surface_candidate." + "0" * 24

    with pytest.raises(validator().WitnessValidationError, match="witness_id"):
        validate_dict(tmp_path, source_root, source, fragment)


def test_gate_rejects_substituted_permissive_schema(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment_path = tmp_path / "fragment.json"
    schema_path = tmp_path / "anything-goes.schema.json"
    write_json(fragment_path, fragment)
    write_json(schema_path, {"$schema": "https://json-schema.org/draft/2020-12/schema"})

    with pytest.raises(validator().WitnessValidationError, match="canonical schema|schema identity"):
        validator().validate_fragment(
            fragment_path=fragment_path,
            source_path=source,
            source_root=source_root,
            schema_path=schema_path,
        )


@pytest.mark.parametrize(
    "path,toxic_value",
    [
        (("contract",), "substituted.contract"),
        (("authority",), "runtime_authority"),
        (("promotion_state",), "accepted"),
        (("source", "encoding"), "OTHER"),
        (("producer", "system"), "other"),
        (("producer", "component"), "other"),
        (("producer", "extractor_id"), "other"),
        (("producer", "extractor_version"), "9.9"),
        (("extraction", "witness_kind"), "other"),
        (("extraction", "ordering"), "other"),
        (("extraction", "span_convention"), "other"),
    ],
)
def test_gate_enforces_each_contract_constant_independently_of_schema_validation(
    tmp_path: Path, monkeypatch, path: tuple[str, ...], toxic_value: str
):
    source_root, source, fragment = build_sample(tmp_path)
    target = fragment
    for key in path[:-1]:
        target = target[key]
    target[path[-1]] = toxic_value
    monkeypatch.setattr(
        validator().jsonschema.Draft202012Validator, "validate", lambda self, instance: None
    )

    with pytest.raises(
        validator().WitnessValidationError,
        match="contract constant|forbidden authority claim",
    ):
        validate_dict(tmp_path, source_root, source, fragment)


@pytest.mark.parametrize("module_getter,error_type", [(builder, "build"), (validator, "validate")])
def test_source_symlink_component_is_rejected(tmp_path: Path, module_getter, error_type: str):
    real_root = tmp_path / "real"
    real_root.mkdir()
    real_dir = real_root / "actual"
    real_dir.mkdir()
    real_source = real_dir / "scene.md"
    real_source.write_text("Kael waited.\n", encoding="utf-8")
    linked = real_root / "linked"
    linked.symlink_to(real_dir, target_is_directory=True)
    source = linked / "scene.md"

    if error_type == "build":
        with pytest.raises(module_getter().WitnessBuildError, match="source|symlink"):
            module_getter().build_fragment(source, real_root)
    else:
        fragment = builder().build_fragment(real_source, real_root)
        fragment["source"]["vault_relative_path"] = "linked/scene.md"
        with pytest.raises(module_getter().WitnessValidationError, match="source|symlink"):
            validate_dict(tmp_path, real_root, source, fragment)


def test_builder_source_read_is_descriptor_bound_across_path_swap(tmp_path: Path, monkeypatch):
    source_root, source, expected = build_sample(tmp_path, "Kael waited.\n")
    replacement = tmp_path / "replacement.md"
    replacement.write_text("Xyraleth arrived.\n", encoding="utf-8")
    original_open = builder().os.open
    swapped = False

    def swapping_open(path, flags, *args, **kwargs):
        nonlocal swapped
        fd = original_open(path, flags, *args, **kwargs)
        if path == source.name and not (flags & os.O_DIRECTORY) and not swapped:
            swapped = True
            os.replace(replacement, source)
        return fd

    monkeypatch.setattr(builder().os, "open", swapping_open)
    actual = builder().build_fragment(source, source_root)
    assert swapped
    assert actual == expected


def test_validator_source_read_is_descriptor_bound_across_path_swap(tmp_path: Path, monkeypatch):
    source_root, source, fragment = build_sample(tmp_path, "Kael waited.\n")
    fragment_path = tmp_path / "fragment.json"
    write_json(fragment_path, fragment)
    replacement = tmp_path / "replacement.md"
    replacement.write_text("Xyraleth arrived.\n", encoding="utf-8")
    original_open = validator().os.open
    swapped = False

    def swapping_open(path, flags, *args, **kwargs):
        nonlocal swapped
        fd = original_open(path, flags, *args, **kwargs)
        if path == source.name and not (flags & os.O_DIRECTORY) and not swapped:
            swapped = True
            os.replace(replacement, source)
        return fd

    monkeypatch.setattr(validator().os, "open", swapping_open)
    result = validator().validate_fragment(
        fragment_path=fragment_path,
        source_path=source,
        source_root=source_root,
        schema_path=SCHEMA_PATH,
    )
    assert swapped
    assert result["valid"] is True


@pytest.mark.parametrize("module_getter", [builder, validator])
def test_source_read_os_errors_are_contract_errors(tmp_path: Path, monkeypatch, module_getter):
    source_root, source, fragment = build_sample(tmp_path)
    module = module_getter()
    monkeypatch.setattr(module.os, "read", lambda *_: (_ for _ in ()).throw(OSError("toxic read")))

    if module is builder():
        with pytest.raises(module.WitnessBuildError, match="cannot read source"):
            module.build_fragment(source, source_root)
    else:
        with pytest.raises(module.WitnessValidationError, match="cannot read source"):
            validate_dict(tmp_path, source_root, source, fragment)


def test_stdout_emission_refuses_regular_file_using_checked_duplicate(tmp_path: Path):
    output = tmp_path / "forbidden.json"
    fd = os.open(output, os.O_WRONLY | os.O_CREAT, 0o600)
    try:
        with pytest.raises(builder().WitnessBuildError, match="FIFO"):
            builder()._emit_stdout(b"toxic", fd)
    finally:
        os.close(fd)
    assert output.read_bytes() == b""


@pytest.mark.parametrize("operation", ["fstat", "write"])
def test_stdout_fstat_and_write_errors_are_contract_errors(monkeypatch, operation: str):
    read_fd, write_fd = os.pipe()
    module = builder()
    try:
        monkeypatch.setattr(
            module.os,
            operation,
            lambda *_: (_ for _ in ()).throw(OSError(f"toxic {operation}")),
        )
        with pytest.raises(module.WitnessBuildError, match="stdout"):
            module._emit_stdout(b"payload", write_fd)
    finally:
        os.close(read_fd)
        os.close(write_fd)


def test_stdout_emission_refuses_character_device():
    fd = os.open("/dev/null", os.O_WRONLY)
    try:
        with pytest.raises(builder().WitnessBuildError, match="FIFO"):
            builder()._emit_stdout(b"toxic", fd)
    finally:
        os.close(fd)


def test_stdout_emission_refuses_socket():
    left, right = socket.socketpair()
    try:
        with pytest.raises(builder().WitnessBuildError, match="FIFO"):
            builder()._emit_stdout(b"toxic", left.fileno())
        right.setblocking(False)
        with pytest.raises(BlockingIOError):
            right.recv(1)
    finally:
        left.close()
        right.close()


def test_stdout_emission_retries_partial_writes(monkeypatch):
    read_fd, write_fd = os.pipe()
    writes: list[bytes] = []

    def partial_write(fd: int, payload) -> int:
        chunk = bytes(payload[:2])
        writes.append(chunk)
        return len(chunk)

    try:
        monkeypatch.setattr(builder().os, "write", partial_write)
        builder()._emit_stdout(b"payload", write_fd)
    finally:
        os.close(read_fd)
        os.close(write_fd)
    assert b"".join(writes) == b"payload"
    assert len(writes) > 1


def test_builder_nul_source_path_is_contract_error(tmp_path: Path):
    source_root = tmp_path / "vault"
    source_root.mkdir()
    with pytest.raises(builder().WitnessBuildError):
        builder().build_fragment(f"{source_root}/toxic\0scene.md", source_root)


def test_validator_nul_source_path_is_contract_error(tmp_path: Path):
    source_root, source, fragment = build_sample(tmp_path)
    fragment_path = tmp_path / "fragment.json"
    write_json(fragment_path, fragment)
    with pytest.raises(validator().WitnessValidationError):
        validator().validate_fragment(
            fragment_path=fragment_path,
            source_path=f"{source_root}/toxic\0scene.md",
            source_root=source_root,
            schema_path=SCHEMA_PATH,
        )


@pytest.mark.parametrize("module_getter", [builder, validator])
def test_source_descriptor_close_failure_is_contract_error(tmp_path: Path, monkeypatch, module_getter):
    source_root, source, fragment = build_sample(tmp_path)
    module = module_getter()
    real_close = os.close
    failed = False

    def close_then_fail(fd: int) -> None:
        nonlocal failed
        real_close(fd)
        if not failed:
            failed = True
            raise OSError("toxic close")

    monkeypatch.setattr(module.os, "close", close_then_fail)
    if module is builder():
        with pytest.raises(module.WitnessBuildError, match="close"):
            module.build_fragment(source, source_root)
    else:
        with pytest.raises(module.WitnessValidationError, match="close"):
            validate_dict(tmp_path, source_root, source, fragment)


@pytest.mark.parametrize("module_getter", [builder, validator])
def test_source_descriptor_close_failure_preserves_primary_error(
    tmp_path: Path, monkeypatch, module_getter
):
    source_root, source, fragment = build_sample(tmp_path)
    module = module_getter()
    real_close = os.close

    def close_then_fail(fd: int) -> None:
        real_close(fd)
        raise OSError("toxic close")

    monkeypatch.setattr(module.os, "read", lambda *_: (_ for _ in ()).throw(OSError("toxic read")))
    monkeypatch.setattr(module.os, "close", close_then_fail)
    if module is builder():
        with pytest.raises(module.WitnessBuildError, match="cannot read source"):
            module.build_fragment(source, source_root)
    else:
        with pytest.raises(module.WitnessValidationError, match="cannot read source"):
            validate_dict(tmp_path, source_root, source, fragment)
