from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import pytest


WORKSPACE = Path(__file__).resolve().parents[1]
GATE_PATH = WORKSPACE / "gates" / "validate_osp_v0_1.py"
SCHEMA_PATH = WORKSPACE / "contracts" / "osp-v0.1" / "ob_scene_package.v0.1.schema.json"
PACKAGE_PATH = WORKSPACE / "fixtures" / "kenney-mini-arena" / "mini_arena.osp.json"
EXPECTED_PATH = WORKSPACE / "fixtures" / "kenney-mini-arena" / "expected_counts.json"


def _load_gate():
    spec = importlib.util.spec_from_file_location("validate_osp_v0_1", GATE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load gate: {GATE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _fixture():
    return _load_json(PACKAGE_PATH)


def _schema():
    return _load_json(SCHEMA_PATH)


def _expected():
    return _load_json(EXPECTED_PATH)


def _expected_counts():
    return {
        key: value
        for key, value in _expected().items()
        if key != "normalized_sha256"
    }


def _validate(package, expected=None):
    gate = _load_gate()
    return gate.validate_package(
        package,
        schema=_schema(),
        expected_counts=_expected() if expected is None else expected,
    )


def _node(package, node_id: str):
    return next(node for node in package["scene"]["nodes"] if node["id"] == node_id)


def _reverse_object_keys(value):
    if isinstance(value, dict):
        return {key: _reverse_object_keys(value[key]) for key in reversed(list(value))}
    if isinstance(value, list):
        return [_reverse_object_keys(item) for item in value]
    return value


def test_kenney_mini_arena_package_is_accepted():
    result = _validate(_fixture())

    assert result["valid"] is True
    assert result["counts"] == _expected_counts()
    assert len(result["normalized_sha256"]) == 64


def test_normalized_hash_is_stable_under_object_key_reordering():
    gate = _load_gate()
    package = _fixture()

    original = gate.normalized_package_hash(package)
    reordered = gate.normalized_package_hash(_reverse_object_keys(package))

    assert reordered == original


def test_missing_asset_resource_is_rejected():
    package = _fixture()
    package["resources"] = [
        resource for resource in package["resources"] if resource["id"] != "asset.banner"
    ]

    with pytest.raises(Exception, match="resource"):
        _validate(package)


def test_duplicate_node_id_is_rejected():
    package = _fixture()
    duplicate = copy.deepcopy(package["scene"]["nodes"][0])
    package["scene"]["nodes"].append(duplicate)

    with pytest.raises(Exception, match="duplicate.*node|node.*duplicate"):
        _validate(package)


def test_unknown_parent_id_is_rejected():
    package = _fixture()
    _node(package, "instance.banner_1")["parent_id"] = "group.missing"

    with pytest.raises(Exception, match="parent"):
        _validate(package)


def test_malformed_transform_is_rejected():
    package = _fixture()
    _node(package, "instance.banner_1")["transform"]["position"] = [0.0, 1.0]

    with pytest.raises(Exception, match="schema|transform|position"):
        _validate(package)


def test_missing_collision_intent_is_rejected():
    package = _fixture()
    del _node(package, "primitive.floor")["primitive"]["collision"]

    with pytest.raises(Exception, match="schema|collision"):
        _validate(package)


def test_omitted_attached_scripts_is_rejected():
    package = _fixture()
    del package["attached_scripts"]

    with pytest.raises(Exception, match="schema|attached_scripts"):
        _validate(package)


def test_omitted_required_runtime_services_is_rejected():
    package = _fixture()
    del package["required_runtime_services"]

    with pytest.raises(Exception, match="schema|required_runtime_services"):
        _validate(package)


def test_godot_specific_csgbox3d_primitive_is_rejected():
    package = _fixture()
    _node(package, "primitive.floor")["primitive"]["kind"] = "CSGBox3D"

    with pytest.raises(Exception, match="schema|primitive|CSGBox3D"):
        _validate(package)


def test_unresolved_shared_material_reference_is_rejected():
    package = _fixture()
    _node(package, "instance.tree_1")["material_binding_id"] = "material.missing"

    with pytest.raises(Exception, match="resource|material"):
        _validate(package)


def test_kenney_acceptance_count_drift_is_rejected():
    package = _fixture()
    package["scene"]["nodes"] = [
        node for node in package["scene"]["nodes"] if node["id"] != "instance.tree_2"
    ]

    with pytest.raises(Exception, match="count|tree_instances|asset_instances"):
        _validate(package)


def test_collision_grant_is_rejected_by_v0_1():
    package = _fixture()
    _node(package, "primitive.floor")["primitive"]["collision"]["enabled"] = True

    with pytest.raises(Exception, match="schema|collision"):
        _validate(package)


def test_non_floor_primitive_role_is_rejected_by_v0_1():
    package = _fixture()
    _node(package, "primitive.floor")["role"] = "wall"

    with pytest.raises(Exception, match="schema|floor|role"):
        _validate(package)


def test_incomplete_model_material_dependency_is_rejected():
    package = _fixture()
    banner = next(
        resource for resource in package["resources"] if resource["id"] == "asset.banner"
    )
    banner["dependencies"] = []

    with pytest.raises(Exception, match="dependency|material"):
        _validate(package)


def test_collinear_coordinate_axes_are_rejected():
    package = _fixture()
    package["coordinate_system"]["forward_axis"] = "+Y"

    with pytest.raises(Exception, match="axis|coordinate"):
        _validate(package)


def test_divergent_asset_material_binding_is_rejected():
    package = _fixture()
    package["resources"].append(
        {
            "id": "material.second",
            "kind": "material",
            "uri": "fixture://kenney-mini-arena/materials/second.material",
            "dependencies": [],
        }
    )
    tree_resource = next(
        resource for resource in package["resources"] if resource["id"] == "asset.tree"
    )
    tree_resource["dependencies"].append("material.second")
    _node(package, "instance.tree_1")["material_binding_id"] = "material.second"

    with pytest.raises(Exception, match="shared material|material binding"):
        _validate(package)


def test_transform_composition_convention_is_explicit():
    package = _fixture()

    assert package["coordinate_system"]["transform_convention"] == {
        "vector_convention": "column",
        "euler_interpretation": "intrinsic",
        "local_matrix_equation": "T*R_Y*R_X*R_Z*S",
        "global_matrix_equation": "M_parent*M_local",
    }


def test_non_yxz_rotation_order_is_rejected_by_v0_1():
    package = _fixture()
    _node(package, "instance.banner_1")["transform"]["rotation"]["order"] = "XYZ"

    with pytest.raises(Exception, match="schema|order|YXZ"):
        _validate(package)


def test_opposite_coordinate_axes_are_rejected():
    package = _fixture()
    package["coordinate_system"]["forward_axis"] = "-Y"

    with pytest.raises(Exception, match="axis|coordinate"):
        _validate(package)


def test_governing_input_authority_statuses_are_not_promoted():
    capability_manifest = (
        WORKSPACE / "manifests" / "kenney-mini-arena-capability-manifest.v0.1.yaml"
    ).read_text(encoding="utf-8")
    donor_brief = (
        WORKSPACE / "contracts" / "vault-story-donor-equivalence" / "README.md"
    ).read_text(encoding="utf-8")
    osp_readme = (
        WORKSPACE / "contracts" / "osp-v0.1" / "README.md"
    ).read_text(encoding="utf-8")

    assert "authority: observational_non_canonical" in capability_manifest
    assert "Status: active discovery, non-normative" in donor_brief
    assert "observational, non-canonical capability evidence" in osp_readme
    assert "active, non-normative discovery constraints" in osp_readme


def test_expected_normalized_hash_is_pinned():
    assert _expected()["normalized_sha256"] == (
        "102f450e52e32cae3ec320aad918c51d22254353acef03ff0265cdc3715a7589"
    )


def test_validly_shaped_hierarchy_drift_is_rejected():
    package = _fixture()
    _node(package, "instance.banner_1")["parent_id"] = "root.main"

    with pytest.raises(Exception, match="hash|acceptance"):
        _validate(package)


def test_validly_shaped_local_transform_drift_is_rejected():
    package = _fixture()
    _node(package, "instance.banner_1")["transform"]["position"][0] = 9.0

    with pytest.raises(Exception, match="hash|acceptance"):
        _validate(package)


def test_node_order_drift_is_rejected():
    package = _fixture()
    package["scene"]["nodes"][0], package["scene"]["nodes"][1] = (
        package["scene"]["nodes"][1],
        package["scene"]["nodes"][0],
    )

    with pytest.raises(Exception, match="hash|acceptance"):
        _validate(package)


def test_camera_environment_must_match_scene_environment_binding():
    package = _fixture()
    package["resources"].append(
        {
            "id": "environment.second",
            "kind": "environment",
            "uri": "fixture://kenney-mini-arena/environments/second.environment",
            "dependencies": [],
        }
    )
    _node(package, "camera.main")["camera"]["environment_binding_id"] = "environment.second"

    with pytest.raises(Exception, match="environment"):
        _validate(package)


@pytest.mark.parametrize("field", ["attached_scripts", "required_runtime_services"])
def test_nonempty_closed_world_runtime_sets_are_unconditionally_rejected(field):
    gate = _load_gate()
    package = _fixture()
    package[field] = ["runtime.forbidden"]

    with pytest.raises(Exception, match="schema|empty|runtime|script"):
        gate.validate_package(package, schema=_schema(), expected_counts=None)


def test_external_file_schema_reference_is_rejected_without_retrieval(tmp_path):
    gate = _load_gate()
    external_schema = tmp_path / "external.schema.json"
    external_schema.write_text('{"type":"object"}\n', encoding="utf-8")
    hostile_schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$ref": external_schema.as_uri(),
    }

    with pytest.raises(gate.OSPValidationError, match="external|reference|\\$ref"):
        gate.validate_package(_fixture(), schema=hostile_schema, expected_counts=None)


@pytest.mark.parametrize(
    ("keyword", "reference"),
    [
        ("$ref", "https://example.invalid/schema.json"),
        ("$ref", "relative.schema.json"),
        ("$dynamicRef", "https://example.invalid/dynamic.json"),
    ],
)
def test_all_nonfragment_schema_references_are_rejected(keyword, reference):
    gate = _load_gate()
    hostile_schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        keyword: reference,
    }

    with pytest.raises(gate.OSPValidationError, match="external schema reference"):
        gate.validate_package(_fixture(), schema=hostile_schema, expected_counts=None)


def test_self_contained_fragment_schema_reference_remains_supported():
    gate = _load_gate()
    local_schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$defs": {
            "package": {
                "type": "object",
                "required": ["osp_version"],
                "properties": {"osp_version": {"const": "0.1"}},
            }
        },
        "$ref": "#/$defs/package",
    }

    result = gate.validate_package(
        _fixture(), schema=local_schema, expected_counts=None
    )

    assert result["valid"] is True
