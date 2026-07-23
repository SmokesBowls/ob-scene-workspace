from __future__ import annotations

import copy
import ast
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

import pytest


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.pass2 import trusted_pass2_candidate_builder as builder_module
from tools.pass2 import validate_pass2_candidate_fragment as validator_module


BASELINE_COMMIT = "3bb9b85be7949b299ff12ab67fffe246363a1581"
BUILDER_PATH = ROOT / "tools/pass2/trusted_pass2_candidate_builder.py"
VALIDATOR_PATH = ROOT / "tools/pass2/validate_pass2_candidate_fragment.py"
LOCK_PATH = ROOT / "config/pass2/trusted_ticket1_upstream.lock.json"
RECEIPT1_PATH = (
    ROOT
    / "evidence/mettaext-scene-source-witness-v0.1"
    / "ticket-1.validation-receipt.v0.1.json"
)
WITNESS_PATH = (
    ROOT
    / "fixtures/mettaext-scene-source-witness-v0.1"
    / "scene_01.source-witness.json"
)
FIXTURE2_PATH = (
    ROOT
    / "fixtures/pass2_candidate_fragment"
    / "scene_01.candidate-fragment.v0.1.json"
)
OUTPUT2_PATH = (
    ROOT
    / "candidates/pass2"
    / "scene_01.candidate-fragment.v0.1.json"
)
RECEIPT2_PATH = (
    ROOT
    / "evidence/mettaext-pass2-candidate-fragment-v0.1"
    / "ticket-2.validation-receipt.v0.1.json"
)
EXPECTED_RECEIPT_HASH = "901bea232c182d78f79e4af80e3f56f0077808c2d7ecdd58c76ce70928960893"
EXPECTED_RECEIPT_FILE_SHA256 = "46e477869e3849591c5bbf04bae41400c3dcab5974c142e444626c9960e16763"
EXPECTED_WITNESS_COUNT = 80
EXPECTED_CANDIDATE_COUNT = 28


def builder():
    return builder_module


def validator():
    return validator_module


def strict_load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def candidate_bytes(fragment: dict[str, Any]) -> bytes:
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


def valid_fragment() -> dict[str, Any]:
    return builder().build_candidate_fragment()


def reidentify(candidate: dict[str, Any]) -> None:
    body = {key: value for key, value in candidate.items() if key != "candidate_id"}
    raw = json.dumps(
        body,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")
    candidate["candidate_id"] = "candidate.entity_reference." + hashlib.sha256(raw).hexdigest()


def validate(fragment: dict[str, Any]) -> dict[str, Any]:
    return validator().validate_candidate_fragment_bytes(candidate_bytes(fragment))


def test_ticket2_implementation_paths_begin_red():
    assert BUILDER_PATH.is_file()
    assert VALIDATOR_PATH.is_file()


def test_repository_root_is_derived_from_code_location_not_cwd_or_environment(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("OB_SCENE_ROOT", str(tmp_path / "toxic"))
    monkeypatch.setenv("PASS2_TRUST_LOCK", str(tmp_path / "toxic-lock.json"))

    assert builder().resolve_repository_root() == ROOT
    assert validator().resolve_repository_root() == ROOT


def test_builder_verifies_fixed_ticket1_chain_and_all_eight_artifacts():
    trusted = builder().load_trusted_ticket1_state()

    assert trusted["lock"]["expected_receipt_hash"] == EXPECTED_RECEIPT_HASH
    assert trusted["lock"]["expected_receipt_file_sha256"] == EXPECTED_RECEIPT_FILE_SHA256
    assert trusted["receipt"]["independent_review"]["verdict"] == "PASS"
    assert len(trusted["artifacts"]) == 8
    assert len(trusted["witnesses"]) == EXPECTED_WITNESS_COUNT


def test_builder_creates_one_unknown_candidate_per_distinct_surface_in_first_occurrence_order():
    fragment = valid_fragment()
    witnesses = strict_load(WITNESS_PATH)["witnesses"]
    expected_surfaces: list[str] = []
    for witness in witnesses:
        if witness["surface"] not in expected_surfaces:
            expected_surfaces.append(witness["surface"])

    assert len(fragment["candidates"]) == EXPECTED_CANDIDATE_COUNT
    assert [candidate["surface"] for candidate in fragment["candidates"]] == expected_surfaces
    assert all(candidate["proposed_kind"] == "unknown_entity_like" for candidate in fragment["candidates"])
    assert all(candidate["confidence_basis_points"] == 0 for candidate in fragment["candidates"])


def test_builder_groups_every_exact_surface_and_preserves_source_order():
    fragment = valid_fragment()
    witnesses = strict_load(WITNESS_PATH)["witnesses"]
    expected: dict[str, list[str]] = {}
    for witness in witnesses:
        expected.setdefault(witness["surface"], []).append(witness["witness_id"])

    for candidate in fragment["candidates"]:
        ids = expected[candidate["surface"]]
        assert candidate["witness_ids"] == ids
        assert candidate["occurrence_count"] == len(ids)
        assert candidate["rationale_codes"] == [
            "repeated_surface" if len(ids) > 1 else "single_surface",
            "unresolved_semantic_kind",
        ]


def test_builder_candidate_ids_bind_full_canonical_body_sha256():
    for candidate in valid_fragment()["candidates"]:
        expected = copy.deepcopy(candidate)
        reidentify(expected)
        assert candidate["candidate_id"] == expected["candidate_id"]
        assert len(candidate["candidate_id"].removeprefix("candidate.entity_reference.")) == 64


def test_builder_is_byte_deterministic_and_accounts_for_all_witnesses():
    first = builder().serialize_canonical_json(valid_fragment())
    second = builder().serialize_canonical_json(valid_fragment())
    fragment = json.loads(first)

    assert first == second
    assert first.endswith(b"\n")
    assert sum(candidate["occurrence_count"] for candidate in fragment["candidates"]) == 80
    assert fragment["candidate_set"]["candidate_count"] == 28


def test_builder_source_contains_no_legacy_pass3_world_rules_or_authority_wiring():
    source = BUILDER_PATH.read_text(encoding="utf-8").lower()
    forbidden = [
        "pass2_enhanced",
        "filter_entities",
        "pass3_merge",
        "world_rules",
        "godot",
        "runtime_admitted",
        "spawnable",
    ]
    for token in forbidden:
        assert token not in source


def test_builder_cli_accepts_only_candidate_output_path(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(sys, "argv", [str(BUILDER_PATH), "--trust-lock", "toxic.json"])
    with pytest.raises(SystemExit):
        builder().main()
    assert not (tmp_path / "toxic.json").exists()


def test_output_path_rejects_absolute_traversal_and_non_candidate_paths(tmp_path: Path):
    module = builder()
    for supplied in [
        str(tmp_path / "absolute.json"),
        "../escape.json",
        "candidates/pass2/../escape.json",
        "fixtures/pass2_candidate_fragment/forbidden.json",
        "candidates/other/forbidden.json",
        "candidates/pass2/other.candidate-fragment.v0.1.json",
    ]:
        with pytest.raises(module.CandidateBuildError):
            module.validate_requested_output_path(ROOT, supplied)


def test_output_path_rejects_symlink_redirection(tmp_path: Path):
    root = tmp_path / "repo"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    (root / "candidates").mkdir()
    (root / "candidates/pass2").symlink_to(outside, target_is_directory=True)

    with pytest.raises(builder().CandidateBuildError, match="symlink|directory"):
        builder().validate_requested_output_path(
            root, "candidates/pass2/scene_01.candidate-fragment.v0.1.json"
        )


def test_atomic_writer_writes_only_validated_candidate_destination(tmp_path: Path):
    root = tmp_path / "repo"
    root.mkdir()
    output = builder().validate_requested_output_path(
        root, "candidates/pass2/scene_01.candidate-fragment.v0.1.json"
    )
    payload = b'{"proposal":"only"}\n'
    builder().write_candidate_atomically(output, payload, repository_root=root)

    assert output.read_bytes() == payload
    assert [path for path in root.rglob("*") if path.is_file()] == [output]


def test_fixed_trusted_input_loaders_reject_symlink_redirection(tmp_path: Path):
    real = tmp_path / "real.json"
    real.write_bytes(LOCK_PATH.read_bytes())
    linked = tmp_path / "linked.json"
    linked.symlink_to(real)

    with pytest.raises(builder().CandidateBuildError, match="link|trusted"):
        builder().load_strict_json_bytes(linked)
    with pytest.raises(validator().CandidateValidationError, match="link|trusted"):
        validator().load_fixed_trusted_file(linked, "lock")


def test_strict_json_rejects_duplicate_keys_and_nonfinite_numbers(tmp_path: Path):
    for raw in [
        b'{"a":1,"a":1}',
        b'{"a":NaN}',
        b'{"a":Infinity}',
        b'{"a":1e999}',
    ]:
        with pytest.raises(validator().CandidateValidationError):
            validator().strict_json_loads(raw)
        path = tmp_path / "toxic-strict-json.json"
        try:
            path.write_bytes(raw)
            with pytest.raises(builder().CandidateBuildError):
                builder().load_strict_json_bytes(path)
        finally:
            path.unlink(missing_ok=True)


def test_lock_rejects_missing_malformed_altered_or_extra_fields(tmp_path: Path):
    module = validator()
    lock = strict_load(LOCK_PATH)
    toxic_values = [
        {},
        {**lock, "expected_receipt_hash": "0" * 64},
        {**lock, "extra": True},
        {**lock, "version": 2},
    ]
    for toxic in toxic_values:
        with pytest.raises(module.CandidateValidationError):
            module.verify_lock_bytes_and_fields(candidate_bytes(toxic))
    with pytest.raises(module.CandidateValidationError):
        module.verify_lock_bytes_and_fields(b"not-json")
    with pytest.raises(module.CandidateValidationError):
        module.load_fixed_trusted_file(tmp_path / "missing.lock.json", "lock")


def test_receipt_rejects_altered_file_bytes_and_incorrect_canonical_hash():
    module = validator()
    lock = module.verify_lock_bytes_and_fields(LOCK_PATH.read_bytes())
    raw = RECEIPT1_PATH.read_bytes()
    with pytest.raises(module.CandidateValidationError, match="receipt file"):
        module.verify_receipt_file_and_canonical_hash(lock, raw + b" ")

    toxic_lock = dict(lock)
    toxic_lock["expected_receipt_file_sha256"] = hashlib.sha256(raw).hexdigest()
    receipt = json.loads(raw)
    receipt["receipt_hash"] = "0" * 64
    toxic_raw = candidate_bytes(receipt)
    toxic_lock["expected_receipt_file_sha256"] = hashlib.sha256(toxic_raw).hexdigest()
    toxic_lock["expected_receipt_hash"] = "0" * 64
    with pytest.raises(module.CandidateValidationError, match="canonical"):
        module.verify_receipt_file_and_canonical_hash(toxic_lock, toxic_raw)


def test_altered_pinned_artifact_is_rejected():
    artifact = strict_load(RECEIPT1_PATH)["pinned_artifacts"]["fixture"]
    with pytest.raises(validator().CandidateValidationError, match="artifact"):
        validator().verify_artifact_digest(
            "fixture", WITNESS_PATH.read_bytes() + b" ", artifact["sha256"]
        )


def test_validator_accepts_builder_fragment_and_replays_complete_partition():
    result = validate(valid_fragment())

    assert result["valid"] is True
    assert result["candidate_count"] == 28
    assert result["occurrence_count"] == 80
    assert result["all_witness_ids_accounted_for"] is True


@pytest.mark.parametrize(
    "mutation,message",
    [
        (lambda f: f["candidates"][0]["witness_ids"].append("witness.surface_candidate." + "0" * 24), "fabricated|unknown"),
        (lambda f: f["candidates"][0]["witness_ids"].append(f["candidates"][0]["witness_ids"][0]), "duplicate"),
        (lambda f: f["candidates"][1]["witness_ids"].append(f["candidates"][0]["witness_ids"][0]), "more than one|duplicate"),
        (lambda f: f["candidates"][0]["witness_ids"].append(f["candidates"][1]["witness_ids"][0]), "surface"),
        (lambda f: f["candidates"][0]["witness_ids"].pop(), "omitted|partition|occurrence|witness"),
        (lambda f: f["candidates"].append(copy.deepcopy(f["candidates"][0])), "candidate|duplicate"),
        (lambda f: f["candidate_set"].update(candidate_count=999), "candidate count"),
        (lambda f: f["candidates"][0].update(occurrence_count=999), "occurrence count"),
        (lambda f: f["candidates"].reverse(), "ordering"),
        (lambda f: f["candidates"][2]["witness_ids"].reverse(), "witness.*order"),
        (lambda f: f["candidates"][0].update(rationale_codes=["repeated_surface", "unresolved_semantic_kind"]), "rationale"),
        (lambda f: f["candidates"][0].update(confidence_basis_points=1), "confidence"),
        (lambda f: f["candidates"][0].update(confidence_basis_points=0.5), "confidence|integer"),
        (lambda f: f["candidates"][0].update(proposed_kind="person"), "proposed kind"),
        (lambda f: f["candidates"][0].update(candidate_id="candidate.entity_reference." + "0" * 24), "candidate ID"),
        (lambda f: f["candidates"][0].update(candidate_id="candidate.entity_reference." + "0" * 64), "candidate ID"),
    ],
)
def test_candidate_toxics_fail_closed(mutation, message: str):
    fragment = valid_fragment()
    mutation(fragment)
    with pytest.raises(validator().CandidateValidationError, match=message):
        validate(fragment)


def test_recomputed_id_over_wrong_body_is_rejected():
    fragment = valid_fragment()
    candidate = fragment["candidates"][0]
    wrong = copy.deepcopy(candidate)
    wrong["surface"] = "WrongBody"
    reidentify(wrong)
    candidate["candidate_id"] = wrong["candidate_id"]

    with pytest.raises(validator().CandidateValidationError, match="candidate ID"):
        validate(fragment)


def test_same_digest_for_different_canonical_bodies_is_rejected():
    table: dict[str, bytes] = {}
    module = validator()
    module.register_digest(table, "f" * 64, b'{"surface":"Kael"}')
    with pytest.raises(module.CandidateCollisionError, match="different canonical bodies"):
        module.register_digest(table, "f" * 64, b'{"surface":"Elian"}')


@pytest.mark.parametrize(
    "forbidden_key",
    [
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
    ],
)
def test_recursive_authority_claims_are_rejected(forbidden_key: str):
    fragment = valid_fragment()
    fragment["candidates"][0]["nested"] = [{"deeper": {forbidden_key: False}}]

    with pytest.raises(validator().CandidateValidationError, match="forbidden authority"):
        validate(fragment)


def test_unknown_extra_fields_are_closed_world_rejected():
    fragment = valid_fragment()
    fragment["candidates"][0]["harmless_extra"] = "still forbidden"
    with pytest.raises(validator().CandidateValidationError, match="closed-world|field"):
        validate(fragment)


def test_upstream_metadata_must_equal_trusted_material():
    fragment = valid_fragment()
    fragment["upstream"]["receipt_hash"] = "0" * 64
    with pytest.raises(validator().CandidateValidationError, match="upstream"):
        validate(fragment)


def test_validator_does_not_import_builder_or_legacy_routes(monkeypatch):
    raw_source = VALIDATOR_PATH.read_text(encoding="utf-8")
    source = raw_source.lower()
    tree = ast.parse(raw_source)
    imported_modules = {
        alias.name
        for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in node.names
    }
    assert not any("trusted_pass2_candidate_builder" in name for name in imported_modules)
    assert "runpy" not in imported_modules
    assert "importlib" not in imported_modules

    module = validator()
    original_reader = module._read_no_follow
    test_source = Path(__file__).read_bytes()
    mutations = [
        ("tools/pass2/validate_pass2_candidate_fragment.py", raw_source + "\nrunner, = (subprocess.run,)\n"),
        ("tools/pass2/validate_pass2_candidate_fragment.py", raw_source + "\ngetattr(subprocess, 'run')(['/bin/true'])\n"),
        ("tools/pass2/validate_pass2_candidate_fragment.py", raw_source + "\n__import__('runpy').run_module('toxic')\n"),
        (
            "tests/pass2/test_pass2_candidate_fragment.py",
            test_source.decode("utf-8").replace(
                "from tools.pass2 import trusted_pass2_candidate_builder as builder_module",
                "from tools.pass2 import toxic as builder_module",
            ),
        ),
        (
            "tests/pass2/test_pass2_candidate_fragment.py",
            test_source.decode("utf-8").replace(
                "ROOT = Path(__file__).resolve().parents[2]",
                "ROOT = Path.cwd()",
            ),
        ),
        ("tools/pass2/validate_pass2_candidate_fragment.py", raw_source + "\nsubprocess.run(['/bin/true'])\n"),
    ]
    for target, mutation in mutations:
        mutation_bytes = mutation.encode("utf-8")

        def toxic_reader(root: Path, parts: tuple[str, ...], *, _target=target, _data=mutation_bytes):
            if "/".join(parts) == _target:
                return _data
            return original_reader(root, parts)

        monkeypatch.setattr(module, "_read_no_follow", toxic_reader)
        with pytest.raises(module.CandidateValidationError):
            module._prove_no_forbidden_integration()


def test_fixture_and_output_mismatch_is_rejected():
    with pytest.raises(validator().CandidateValidationError, match="byte"):
        validator().compare_fixture_and_operational_bytes(b"fixture", b"output")


def test_attempted_trust_anchor_override_is_not_a_cli_capability(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(
        sys,
        "argv",
        [str(VALIDATOR_PATH), "--lock", str(tmp_path / "toxic.json")],
    )
    with pytest.raises(SystemExit):
        validator().main()
    source = VALIDATOR_PATH.read_text(encoding="utf-8")
    assert 'add_argument("--lock"' not in source
    assert 'add_argument("--receipt"' not in source
    assert 'add_argument("--fixture"' not in source
    assert validator().build_validation_receipt.__code__.co_argcount == 0
    assert validator().build_validation_receipt.__code__.co_kwonlyargcount == 0
    proof_env = validator()._minimal_proof_environment()
    assert "PYTHONPATH" not in proof_env
    assert "PYTHONHOME" not in proof_env
    assert "HOME" not in proof_env


def test_declared_ticket2_test_total_matches_collected_suite():
    assert validator().TOXIC_TESTS_EXPECTED == 63
    assert len(validator().PINNED_TOXIC_TEST_NODE_IDS) == 63
    assert len(set(validator().PINNED_TOXIC_TEST_NODE_IDS)) == 63


def test_validation_receipt_is_evidence_only_and_binds_required_acceptance_fields():
    receipt = validator().build_validation_receipt()

    assert receipt["authority"] == "validation_evidence"
    assert receipt["promotion_state"] == "proposal_only"
    assert receipt["baseline_git_commit"] == BASELINE_COMMIT
    assert receipt["candidate_count"] == 28
    assert receipt["occurrence_count"] == 80
    assert len(receipt["upstream_artifacts"]) == 8
    assert receipt["toxic_tests"]["collected"] == 63
    assert receipt["toxic_tests"]["passed"] == 63
    assert receipt["toxic_tests"]["returncode"] == 0
    assert receipt["toxic_tests"]["pinned_node_ids"] == list(
        validator().PINNED_TOXIC_TEST_NODE_IDS
    )
    assert receipt["toxic_tests"]["subprocess_isolation"] == {
        "environment_mode": "explicit_allowlist",
        "environment_keys": ["LANG", "LC_ALL", "PATH", "PYTEST_DISABLE_PLUGIN_AUTOLOAD"],
        "python_flags": ["-I", "-B"],
        "cwd_import_precedence": False,
        "python_environment_ignored": True,
        "user_site_enabled": False,
        "stdin": "DEVNULL",
    }
    assert receipt["protected_legacy"]["unchanged"] is True
    assert "tier3/mettaext/passroom/pass3_merge.py" in receipt["protected_legacy"]["files"]
    assert receipt["acceptance"]["ALL_80_WITNESSES_ACCOUNTED_FOR"] is True
    assert receipt["acceptance"]["PASS3_CONSUMPTION"] is False
    assert receipt["acceptance"]["RUNTIME_ACTIVITY"] is False
    assert receipt["acceptance"]["CANON_ACTIVITY"] is False


def test_committed_fixture_and_operational_output_are_independently_valid_and_identical():
    assert FIXTURE2_PATH.is_file()
    assert OUTPUT2_PATH.is_file()
    fixture_result = validator().validate_candidate_fragment_bytes(FIXTURE2_PATH.read_bytes())
    output_result = validator().validate_candidate_fragment_bytes(OUTPUT2_PATH.read_bytes())
    validator().compare_fixture_and_operational_bytes(
        FIXTURE2_PATH.read_bytes(), OUTPUT2_PATH.read_bytes()
    )

    assert fixture_result == output_result
    assert FIXTURE2_PATH.read_bytes() == builder().serialize_canonical_json(valid_fragment())


def test_ticket2_receipt_is_written_only_after_fixed_outputs_validate():
    assert RECEIPT2_PATH.is_file()
    receipt = validator().strict_json_loads(RECEIPT2_PATH.read_bytes())

    assert receipt["authority"] == "validation_evidence"
    assert receipt["promotion_state"] == "proposal_only"
    assert receipt["receipt_hash"] == validator().compute_receipt_hash(receipt)
    assert receipt["candidate_fixture_sha256"] == hashlib.sha256(FIXTURE2_PATH.read_bytes()).hexdigest()
    assert receipt["operational_candidate_sha256"] == hashlib.sha256(OUTPUT2_PATH.read_bytes()).hexdigest()
    assert receipt["baseline_git_commit"] == BASELINE_COMMIT
    assert receipt["lock_sha256"] == hashlib.sha256(LOCK_PATH.read_bytes()).hexdigest()
    assert receipt["toxic_tests"]["collected"] == 63
    assert receipt["toxic_tests"]["passed"] == 63
    assert receipt["toxic_tests"]["returncode"] == 0
    assert receipt["toxic_tests"]["pinned_node_ids"] == list(
        validator().PINNED_TOXIC_TEST_NODE_IDS
    )
    assert receipt["toxic_tests"]["subprocess_isolation"]["environment_mode"] == "explicit_allowlist"
    assert receipt["toxic_tests"]["subprocess_isolation"]["python_flags"] == ["-I", "-B"]
    assert receipt["candidate_count"] == 28
    assert receipt["occurrence_count"] == 80
    assert receipt["all_witness_ids_accounted_for"] is True
    ticket1 = strict_load(RECEIPT1_PATH)
    assert receipt["upstream_artifacts"] == ticket1["pinned_artifacts"]
    assert receipt["protected_legacy"]["unchanged"] is True
    assert "tier3/mettaext/passroom/pass3_merge.py" in receipt["protected_legacy"]["files"]
    assert receipt["protected_workspace"]["unchanged"] is True
    assert receipt["forbidden_activity_proof"]["findings"] == 0
    assert all(item["returncode"] == 0 for item in receipt["proof_subprocesses"])
    for metadata in receipt["ticket2_artifacts"].values():
        assert hashlib.sha256((ROOT / metadata["path"]).read_bytes()).hexdigest() == metadata["sha256"]
    assert receipt["acceptance"]["PASS3_CONSUMPTION"] is False
    assert receipt["acceptance"]["RUNTIME_ACTIVITY"] is False
    assert receipt["acceptance"]["CANON_ACTIVITY"] is False
    assert all(
        value is True
        for key, value in receipt["acceptance"].items()
        if key not in {"PASS3_CONSUMPTION", "RUNTIME_ACTIVITY", "CANON_ACTIVITY"}
    )
