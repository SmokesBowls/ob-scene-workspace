from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import subprocess
from pathlib import Path

import pytest


WORKSPACE = Path(__file__).resolve().parents[1]
ADAPTER = WORKSPACE / "adapters" / "godot-4"
GATE_PATH = WORKSPACE / "gates" / "validate_godot_adapter_v0_1.py"
PACKAGE_PATH = WORKSPACE / "fixtures" / "kenney-mini-arena" / "mini_arena.osp.json"
EXPECTED_PATH = WORKSPACE / "fixtures" / "kenney-mini-arena" / "expected_counts.json"
FIXTURE_ROOT = Path("/mnt/data-drive/kenny")


def _load_gate():
    spec = importlib.util.spec_from_file_location("validate_godot_adapter_v0_1", GATE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"unable to load adapter gate: {GATE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _expected_counts() -> dict[str, int]:
    expected = json.loads(EXPECTED_PATH.read_text(encoding="utf-8"))
    return {key: value for key, value in expected.items() if key != "normalized_sha256"}


def test_adapter_work_unit_files_exist():
    expected = {
        ADAPTER / "README.md",
        ADAPTER / "project.godot",
        ADAPTER / "main.gd",
        ADAPTER / "osp_loader.gd",
        GATE_PATH,
        Path(__file__),
    }

    assert all(path.is_file() for path in expected)


def _fixture_mounts() -> dict[Path, Path]:
    model_source = FIXTURE_ROOT / "sample/Mini Arena/Models/GLB format"
    model_mount = ADAPTER / "sample/Mini Arena/Models/GLB format"
    mounts = {
        model_mount / "colormap.tres": model_source / "colormap.tres",
        model_mount / "Textures/colormap.png": model_source / "Textures/colormap.png",
        ADAPTER / "scenes/main-environment.tres": FIXTURE_ROOT / "scenes/main-environment.tres",
    }
    for name in ("banner", "column", "tree", "bricks", "statue"):
        mounts[model_mount / f"{name}.glb"] = model_source / f"{name}.glb"
    return mounts


def test_fixture_resource_mounts_are_file_scoped_symlinks():
    assert not (ADAPTER / "sample").is_symlink()
    assert not (ADAPTER / "scenes").is_symlink()
    for mount, source in _fixture_mounts().items():
        assert mount.is_symlink(), mount
        assert mount.resolve() == source


def test_structural_gate_does_not_mutate_frozen_donor_import_metadata():
    gate = _load_gate()
    tracked_paths = sorted(
        set((FIXTURE_ROOT / "sample/Mini Arena").rglob("*.import"))
        | set(_fixture_mounts().values())
    )
    before = {
        path: (
            path.stat().st_mode,
            path.stat().st_size,
            path.stat().st_mtime_ns,
            hashlib.sha256(path.read_bytes()).hexdigest(),
        )
        for path in tracked_paths
    }

    gate.validate_adapter(
        workspace=WORKSPACE,
        package_path=PACKAGE_PATH,
        expected_path=EXPECTED_PATH,
        fixture_root=FIXTURE_ROOT,
        godot_binary="godot",
        visual=False,
    )

    after = {
        path: (
            path.stat().st_mode,
            path.stat().st_size,
            path.stat().st_mtime_ns,
            hashlib.sha256(path.read_bytes()).hexdigest(),
        )
        for path in tracked_paths
    }
    assert after == before


def test_fixture_resources_and_import_sidecars_have_independent_hash_pins():
    gate = _load_gate()
    pins = gate.ACCEPTED_FIXTURE_SHA256

    assert len(pins) == 14
    for relative, expected_hash in pins.items():
        if relative.startswith("donor/"):
            path = FIXTURE_ROOT / relative.removeprefix("donor/")
        else:
            path = ADAPTER / relative.removeprefix("adapter/")
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected_hash


def test_python_gate_has_independent_normalized_package_pin():
    gate = _load_gate()

    assert gate.ACCEPTED_OSP_NORMALIZED_SHA256 == (
        "102f450e52e32cae3ec320aad918c51d22254353acef03ff0265cdc3715a7589"
    )


def test_structural_adapter_gate_reconstructs_frozen_fixture():
    gate = _load_gate()

    result = gate.validate_adapter(
        workspace=WORKSPACE,
        package_path=PACKAGE_PATH,
        expected_path=EXPECTED_PATH,
        fixture_root=FIXTURE_ROOT,
        godot_binary="godot",
        visual=False,
    )

    assert result["valid"] is True
    assert result["osp_normalized_sha256"] == (
        "102f450e52e32cae3ec320aad918c51d22254353acef03ff0265cdc3715a7589"
    )
    assert result["runtime"]["counts"] == _expected_counts()
    assert result["runtime"]["resolved_resource_count"] == 7
    assert result["runtime"]["package_authored_script_count"] == 0
    assert result["runtime"]["required_runtime_service_count"] == 0
    assert result["runtime"]["trusted_adapter_script_count"] == 2
    assert result["runtime"]["collision_node_count"] == 0
    assert result["runtime"]["shared_material_identity_count"] == 1
    assert result["runtime"]["material_override_count"] == 0
    assert result["runtime"]["hierarchy_match"] is True
    assert result["runtime"]["local_transform_match"] is True
    assert result["runtime"]["visibility_match"] is True
    assert result["runtime"]["asset_resource_binding_match"] is True
    assert result["runtime"]["primitive_state_match"] is True
    assert result["runtime"]["camera_state_match"] is True
    assert result["runtime"]["light_state_match"] is True
    assert result["runtime"]["environment_binding_match"] is True
    assert result["runtime"]["recursive_runtime_count_match"] is True
    assert result["runtime"]["asset_scene_path_match"] is True
    assert result["runtime"]["surface_override_count"] == 0
    assert result["runtime"]["runtime_autoload_count"] == 0
    assert result["runtime"]["active_camera_is_declared"] is True


def test_wrong_fixture_root_is_rejected_before_godot_runs(tmp_path):
    gate = _load_gate()

    with pytest.raises(Exception, match="fixture root|mount|resource"):
        gate.validate_adapter(
            workspace=WORKSPACE,
            package_path=PACKAGE_PATH,
            expected_path=EXPECTED_PATH,
            fixture_root=tmp_path,
            godot_binary="godot",
            visual=False,
        )


def test_package_drift_is_rejected_before_godot_runs(tmp_path):
    gate = _load_gate()
    package = json.loads(PACKAGE_PATH.read_text(encoding="utf-8"))
    package["scene"]["nodes"][6]["transform"]["position"][0] = 99.0
    mutated = tmp_path / "mutated.osp.json"
    mutated.write_text(json.dumps(package), encoding="utf-8")

    with pytest.raises(Exception, match="hash|acceptance"):
        gate.validate_adapter(
            workspace=WORKSPACE,
            package_path=mutated,
            expected_path=EXPECTED_PATH,
            fixture_root=FIXTURE_ROOT,
            godot_binary="godot",
            visual=False,
        )


def test_direct_godot_launch_cannot_self_authorize_mutated_package(tmp_path):
    package = json.loads(PACKAGE_PATH.read_text(encoding="utf-8"))
    package["scene"]["nodes"][6]["transform"]["position"][0] = 99.0
    mutated = tmp_path / "self-authorized.osp.json"
    mutated.write_text(json.dumps(package), encoding="utf-8")
    mutated_hash = hashlib.sha256(mutated.read_bytes()).hexdigest()

    completed = subprocess.run(
        [
            "godot",
            "--headless",
            "--path",
            str(ADAPTER),
            "--script",
            "res://main.gd",
            "--",
            "--adapter-gate",
            f"--osp-path={mutated}",
            f"--expected-raw-sha256={mutated_hash}",
        ],
        cwd=ADAPTER,
        text=True,
        capture_output=True,
        check=False,
        timeout=180,
    )

    assert completed.returncode != 0
    assert "independent fixture pin" in completed.stdout + completed.stderr


def test_adapter_source_excludes_deferred_systems():
    source = "\n".join(
        (ADAPTER / name).read_text(encoding="utf-8")
        for name in ("main.gd", "osp_loader.gd")
    ).lower()
    forbidden = (
        "markdown",
        "engain",
        "capsule",
        "player control",
        "quest",
        "trixel",
        "timeline mutation",
        "zon mutation",
        "collision generation",
    )

    assert [token for token in forbidden if token in source] == []


def test_adapter_readme_preserves_package_machinery_boundary():
    readme = (ADAPTER / "README.md").read_text(encoding="utf-8")

    assert "Package carries world declaration" in readme
    assert "Adapter contains trusted execution machinery" in readme
    assert "no package-authored scripts" in readme
    assert "does not grant the adapter canon authority" in readme


def test_gate_cli_emits_machine_readable_pass():
    completed = subprocess.run(
        [
            "python",
            str(GATE_PATH),
            "--workspace",
            str(WORKSPACE),
            "--package",
            str(PACKAGE_PATH),
            "--expected",
            str(EXPECTED_PATH),
            "--fixture-root",
            str(FIXTURE_ROOT),
            "--no-visual",
        ],
        cwd=WORKSPACE,
        text=True,
        capture_output=True,
        check=False,
        timeout=180,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr
    report = json.loads(completed.stdout)
    assert report["valid"] is True


@pytest.mark.skipif(not os.environ.get("DISPLAY"), reason="visual proof requires an X11 display")
def test_visual_adapter_gate_renders_nonuniform_frame():
    gate = _load_gate()

    result = gate.validate_adapter(
        workspace=WORKSPACE,
        package_path=PACKAGE_PATH,
        expected_path=EXPECTED_PATH,
        fixture_root=FIXTURE_ROOT,
        godot_binary="godot",
        visual=True,
    )

    render = result["runtime"]["render"]
    assert render["width"] == 960
    assert render["height"] == 540
    assert render["sampled_color_count"] >= 8
    assert render["non_background_sample_count"] >= 16
    assert render["geometry_difference_sample_count"] >= 16

    package = json.loads(PACKAGE_PATH.read_text(encoding="utf-8"))
    expected = json.loads(EXPECTED_PATH.read_text(encoding="utf-8"))
    tampered = json.loads(json.dumps(result["runtime"]))
    tampered["render"]["width"] = 961
    with pytest.raises(gate.GodotAdapterValidationError, match="dimensions"):
        gate._validate_runtime_report(
            tampered,
            package,
            expected,
            result["raw_package_sha256"],
            visual=True,
        )
