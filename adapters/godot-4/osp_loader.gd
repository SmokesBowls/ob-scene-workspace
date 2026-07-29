extends RefCounted

const FIXTURE_PREFIX := "fixture://kenney-mini-arena/"
const MODEL_MOUNT := "res://sample/Mini Arena/Models/GLB format/"
const ENVIRONMENT_MOUNT := "res://scenes/"
const ACCEPTED_PACKAGE_RAW_SHA256 := "1b8d3077dea1dba5d455752027d390504555c780527309974fc44d62fbbf242c"
const EXPECTED_TRANSFORM_CONVENTION := {
    "vector_convention": "column",
    "euler_interpretation": "intrinsic",
    "local_matrix_equation": "T*R_Y*R_X*R_Z*S",
    "global_matrix_equation": "M_parent*M_local",
}


func load_package(package_path: String, expected_raw_sha256: String) -> Dictionary:
    if expected_raw_sha256 != ACCEPTED_PACKAGE_RAW_SHA256:
        return _failure(
            "gate-supplied hash does not match the independent fixture pin"
        )
    var file := FileAccess.open(package_path, FileAccess.READ)
    if file == null:
        return _failure("unable to open package: %s" % package_path)
    var package_bytes := file.get_buffer(file.get_length())
    file.close()

    var hashing := HashingContext.new()
    if hashing.start(HashingContext.HASH_SHA256) != OK:
        return _failure("unable to initialize SHA-256")
    if hashing.update(package_bytes) != OK:
        return _failure("unable to hash package bytes")
    var raw_sha256 := hashing.finish().hex_encode()
    if raw_sha256 != expected_raw_sha256:
        return _failure(
            "raw package SHA-256 mismatch: expected=%s actual=%s"
            % [expected_raw_sha256, raw_sha256]
        )

    var package = JSON.parse_string(package_bytes.get_string_from_utf8())
    if not package is Dictionary:
        return _failure("package JSON root must be an object")
    var contract_error := _validate_adapter_contract(package)
    if not contract_error.is_empty():
        return _failure(contract_error)

    var resolved_result := _resolve_resources(package["resources"])
    if not resolved_result["ok"]:
        return resolved_result
    var resources: Dictionary = resolved_result["resources"]

    var root_result := _create_root(package["scene"]["root"])
    if not root_result["ok"]:
        return root_result
    var scene_root: Node3D = root_result["node"]
    var runtime_nodes := {package["scene"]["root"]["id"]: scene_root}

    var remaining: Array = package["scene"]["nodes"].duplicate(true)
    while not remaining.is_empty():
        var progressed := false
        var deferred: Array = []
        for declaration in remaining:
            var parent_id: String = declaration["parent_id"]
            if not runtime_nodes.has(parent_id):
                deferred.append(declaration)
                continue
            var node_result := _create_declared_node(declaration, resources)
            if not node_result["ok"]:
                scene_root.free()
                return node_result
            var node: Node = node_result["node"]
            runtime_nodes[parent_id].add_child(node)
            runtime_nodes[declaration["id"]] = node
            progressed = true
        if not progressed:
            scene_root.free()
            return _failure("unresolved parent dependency while constructing hierarchy")
        remaining = deferred

    var material_error := _verify_asset_materials(package, runtime_nodes, resources)
    if not material_error.is_empty():
        scene_root.free()
        return _failure(material_error)

    var report := _build_report(
        package,
        scene_root,
        runtime_nodes,
        resources,
        raw_sha256
    )
    return {
        "ok": true,
        "root": scene_root,
        "report": report,
    }


func _validate_adapter_contract(package: Dictionary) -> String:
    if package.get("osp_version") != "0.1":
        return "unsupported OSP version"
    if not package.has("resources") or not package["resources"] is Array:
        return "resources must be an array"
    if not package.has("scene") or not package["scene"] is Dictionary:
        return "scene must be an object"
    if package.get("attached_scripts") != []:
        return "OSP v0.1 requires an explicit empty attached_scripts set"
    if package.get("required_runtime_services") != []:
        return "OSP v0.1 requires an explicit empty required_runtime_services set"
    var coordinates: Dictionary = package.get("coordinate_system", {})
    if coordinates.get("handedness") != "right":
        return "adapter v0.1 requires right-handed coordinates"
    if coordinates.get("up_axis") != "+Y" or coordinates.get("forward_axis") != "-Z":
        return "adapter v0.1 requires +Y up and -Z forward"
    if coordinates.get("transform_convention") != EXPECTED_TRANSFORM_CONVENTION:
        return "unsupported transform composition convention"
    return ""


func _resolve_resources(declarations: Array) -> Dictionary:
    var resources := {}
    for declaration in declarations:
        var resource_id: String = declaration["id"]
        if resources.has(resource_id):
            return _failure("duplicate resource ID: %s" % resource_id)
        var resolved_path := _resolve_fixture_uri(declaration["uri"])
        if resolved_path.is_empty():
            return _failure("unsupported fixture URI: %s" % declaration["uri"])
        if not ResourceLoader.exists(resolved_path):
            return _failure("fixture resource is not imported: %s" % resolved_path)
        var resource = ResourceLoader.load(resolved_path)
        if resource == null:
            return _failure("fixture resource failed to load: %s" % resolved_path)
        var kind_error := _resource_kind_error(resource, declaration["kind"], resource_id)
        if not kind_error.is_empty():
            return _failure(kind_error)
        resources[resource_id] = resource
    return {"ok": true, "resources": resources}


func _resolve_fixture_uri(uri: String) -> String:
    if not uri.begins_with(FIXTURE_PREFIX):
        return ""
    var relative := uri.trim_prefix(FIXTURE_PREFIX)
    if relative.begins_with("models/"):
        return MODEL_MOUNT + relative.trim_prefix("models/")
    if relative.begins_with("materials/"):
        return MODEL_MOUNT + relative.trim_prefix("materials/")
    if relative.begins_with("environments/"):
        return ENVIRONMENT_MOUNT + relative.trim_prefix("environments/")
    return ""


func _resource_kind_error(resource: Resource, kind: String, resource_id: String) -> String:
    match kind:
        "model":
            if not resource is PackedScene:
                return "model resource is not a PackedScene: %s" % resource_id
        "material":
            if not resource is Material:
                return "material resource is not a Material: %s" % resource_id
        "environment":
            if not resource is Environment:
                return "environment resource is not an Environment: %s" % resource_id
        _:
            return "unsupported resource kind: %s" % kind
    return ""


func _create_root(declaration: Dictionary) -> Dictionary:
    var node := Node3D.new()
    node.name = declaration["id"]
    node.set_meta("osp_id", declaration["id"])
    node.set_meta("osp_kind", "scene_root")
    node.set_meta("osp_parent_id", "")
    var transform_error := _apply_transform(node, declaration["transform"])
    if not transform_error.is_empty():
        node.free()
        return _failure(transform_error)
    node.visible = declaration["visible"]
    return {"ok": true, "node": node}


func _create_declared_node(declaration: Dictionary, resources: Dictionary) -> Dictionary:
    var node: Node
    match declaration["kind"]:
        "group":
            node = Node3D.new()
        "asset_instance":
            var packed: PackedScene = resources[declaration["resource_id"]]
            node = packed.instantiate()
            node.set_meta("osp_resource_id", declaration["resource_id"])
        "primitive":
            var mesh_instance := MeshInstance3D.new()
            var box := BoxMesh.new()
            box.size = _vector3(declaration["primitive"]["dimensions"])
            mesh_instance.mesh = box
            node = mesh_instance
        "camera":
            var camera := Camera3D.new()
            var camera_data: Dictionary = declaration["camera"]
            camera.projection = Camera3D.PROJECTION_PERSPECTIVE
            camera.fov = camera_data["fov_degrees"]
            camera.near = camera_data["near"]
            camera.far = camera_data["far"]
            camera.cull_mask = camera_data["cull_mask"]
            camera.current = camera_data["activation"] == "primary"
            node = camera
        "directional_light":
            var light := DirectionalLight3D.new()
            var light_data: Dictionary = declaration["light"]
            light.light_color = Color(
                light_data["color"][0],
                light_data["color"][1],
                light_data["color"][2],
                light_data["color"][3]
            )
            light.light_energy = light_data["energy"]
            light.light_indirect_energy = light_data["indirect_energy"]
            light.shadow_enabled = light_data["shadow"]["enabled"]
            light.shadow_opacity = light_data["shadow"]["opacity"]
            light.light_cull_mask = light_data["cull_mask"]
            node = light
        "environment_binding":
            var wrapper := Node3D.new()
            var world_environment := WorldEnvironment.new()
            world_environment.name = "Environment"
            world_environment.environment = resources[declaration["resource_id"]]
            wrapper.add_child(world_environment)
            node = wrapper
        _:
            return _failure("unsupported node kind: %s" % declaration["kind"])

    node.name = declaration["id"]
    node.set_meta("osp_id", declaration["id"])
    node.set_meta("osp_kind", declaration["kind"])
    node.set_meta("osp_parent_id", declaration["parent_id"])
    if declaration.has("resource_id"):
        node.set_meta("osp_resource_id", declaration["resource_id"])

    if node is Node3D:
        var transform_error := _apply_transform(node, declaration["transform"])
        if not transform_error.is_empty():
            node.free()
            return _failure(transform_error)
        node.visible = declaration["visible"]
    return {"ok": true, "node": node}


func _apply_transform(node: Node3D, declaration: Dictionary) -> String:
    var rotation: Dictionary = declaration["rotation"]
    if rotation.get("representation") != "euler_degrees" or rotation.get("order") != "YXZ":
        return "adapter v0.1 accepts only YXZ Euler-degree transforms"
    node.position = _vector3(declaration["position"])
    node.rotation_order = EULER_ORDER_YXZ
    node.rotation_degrees = _vector3(rotation["degrees"])
    node.scale = _vector3(declaration["scale"])
    return ""


func _verify_asset_materials(
    package: Dictionary,
    runtime_nodes: Dictionary,
    resources: Dictionary
) -> String:
    for declaration in package["scene"]["nodes"]:
        if declaration["kind"] != "asset_instance":
            continue
        var expected_material: Material = resources[declaration["material_binding_id"]]
        var mesh_instances: Array[MeshInstance3D] = []
        _collect_mesh_instances(runtime_nodes[declaration["id"]], mesh_instances)
        if mesh_instances.is_empty():
            return "asset instance contains no MeshInstance3D: %s" % declaration["id"]
        for mesh_instance in mesh_instances:
            if mesh_instance.material_override != null:
                return "package asset unexpectedly has a Godot material override: %s" % declaration["id"]
            for surface_index in range(mesh_instance.mesh.get_surface_count()):
                if mesh_instance.mesh.surface_get_material(surface_index) != expected_material:
                    return "asset material binding mismatch: %s" % declaration["id"]
    return ""


func _collect_mesh_instances(node: Node, output: Array[MeshInstance3D]) -> void:
    if node is MeshInstance3D:
        output.append(node)
    for child in node.get_children():
        _collect_mesh_instances(child, output)


func _build_report(
    package: Dictionary,
    scene_root: Node3D,
    runtime_nodes: Dictionary,
    resources: Dictionary,
    raw_sha256: String
) -> Dictionary:
    var counts := {
        "scene_roots": 1,
        "asset_instances": 0,
        "unique_asset_identities": 0,
        "tree_instances": 0,
        "cameras": 0,
        "directional_lights": 0,
        "environments": 0,
        "generated_primitives": 0,
        "attached_scripts": 0,
        "required_runtime_services": package["required_runtime_services"].size(),
    }
    var model_ids := {}
    var hierarchy := {}
    var local_transforms := {}
    var classes := {}
    var visibility := {}
    var asset_resource_bindings := {}
    for declaration in package["scene"]["nodes"]:
        var node: Node = runtime_nodes[declaration["id"]]
        hierarchy[declaration["id"]] = (
            node.get_parent().get_meta("osp_id", "")
        )
        classes[declaration["id"]] = node.get_class()
        if node is Node3D:
            local_transforms[declaration["id"]] = _runtime_transform(node)
            visibility[declaration["id"]] = node.visible
        match declaration["kind"]:
            "asset_instance":
                counts["asset_instances"] += 1
                model_ids[declaration["resource_id"]] = true
                asset_resource_bindings[declaration["id"]] = node.get_meta(
                    "osp_resource_id", ""
                )
                if declaration["resource_id"] == "asset.tree":
                    counts["tree_instances"] += 1
            "camera":
                counts["cameras"] += 1
            "directional_light":
                counts["directional_lights"] += 1
            "environment_binding":
                counts["environments"] += 1
            "primitive":
                counts["generated_primitives"] += 1
    counts["unique_asset_identities"] = model_ids.size()
    counts["attached_scripts"] = _count_attached_scripts(scene_root)
    hierarchy[package["scene"]["root"]["id"]] = null
    local_transforms[package["scene"]["root"]["id"]] = _runtime_transform(scene_root)
    classes[package["scene"]["root"]["id"]] = scene_root.get_class()
    visibility[package["scene"]["root"]["id"]] = scene_root.visible

    var material_ids := {}
    var override_count := 0
    for declaration in package["scene"]["nodes"]:
        if declaration["kind"] != "asset_instance":
            continue
        var meshes: Array[MeshInstance3D] = []
        _collect_mesh_instances(runtime_nodes[declaration["id"]], meshes)
        for mesh_instance in meshes:
            if mesh_instance.material_override != null:
                override_count += 1
            for surface_index in range(mesh_instance.mesh.get_surface_count()):
                var material := mesh_instance.mesh.surface_get_material(surface_index)
                if material != null:
                    material_ids[material.get_instance_id()] = true

    var primitive_state := {}
    var camera_state := {}
    var light_state := {}
    var environment_state := {}
    for declaration in package["scene"]["nodes"]:
        var runtime_node: Node = runtime_nodes[declaration["id"]]
        match declaration["kind"]:
            "primitive":
                var primitive: MeshInstance3D = runtime_node
                var box: BoxMesh = primitive.mesh
                primitive_state = {
                    "mesh_class": box.get_class(),
                    "dimensions": [box.size.x, box.size.y, box.size.z],
                    "material_is_null": primitive.material_override == null,
                }
            "camera":
                var camera: Camera3D = runtime_node
                camera_state = {
                    "projection": (
                        "perspective"
                        if camera.projection == Camera3D.PROJECTION_PERSPECTIVE
                        else "unsupported"
                    ),
                    "fov_degrees": camera.fov,
                    "near": camera.near,
                    "far": camera.far,
                    "cull_mask": camera.cull_mask,
                    "current": camera.current,
                }
            "directional_light":
                var light: DirectionalLight3D = runtime_node
                light_state = {
                    "color": [
                        light.light_color.r,
                        light.light_color.g,
                        light.light_color.b,
                        light.light_color.a,
                    ],
                    "energy": light.light_energy,
                    "indirect_energy": light.light_indirect_energy,
                    "shadow_enabled": light.shadow_enabled,
                    "shadow_opacity": light.shadow_opacity,
                    "cull_mask": light.light_cull_mask,
                }
            "environment_binding":
                var world_count := 0
                var resource_match := true
                for child in runtime_node.get_children():
                    if child is WorldEnvironment:
                        world_count += 1
                        if child.environment != resources[declaration["resource_id"]]:
                            resource_match = false
                environment_state = {
                    "world_environment_count": world_count,
                    "resource_instance_match": resource_match and world_count == 1,
                }

    return {
        "package_id": package["package_id"],
        "osp_version": package["osp_version"],
        "raw_package_sha256": raw_sha256,
        "counts": counts,
        "resolved_resource_count": resources.size(),
        "package_authored_script_count": counts["attached_scripts"],
        "required_runtime_service_count": counts["required_runtime_services"],
        "trusted_adapter_script_count": 2,
        "collision_node_count": _count_collision_nodes(scene_root),
        "shared_material_identity_count": material_ids.size(),
        "material_override_count": override_count,
        "hierarchy": hierarchy,
        "local_transforms": local_transforms,
        "visibility": visibility,
        "asset_resource_bindings": asset_resource_bindings,
        "classes": classes,
        "primitive_state": primitive_state,
        "camera_state": camera_state,
        "light_state": light_state,
        "environment_state": environment_state,
        "floor_mesh_class": (
            runtime_nodes["primitive.floor"].mesh.get_class()
            if runtime_nodes.has("primitive.floor")
            else ""
        ),
        "render": {},
    }


func _runtime_transform(node: Node3D) -> Dictionary:
    return {
        "position": [node.position.x, node.position.y, node.position.z],
        "rotation_degrees": [
            node.rotation_degrees.x,
            node.rotation_degrees.y,
            node.rotation_degrees.z,
        ],
        "rotation_order": "YXZ",
        "scale": [node.scale.x, node.scale.y, node.scale.z],
    }


func _count_attached_scripts(node: Node) -> int:
    var count := 1 if node.get_script() != null else 0
    for child in node.get_children():
        count += _count_attached_scripts(child)
    return count


func _count_collision_nodes(node: Node) -> int:
    var count := 1 if node is CollisionObject3D or node is CollisionShape3D else 0
    for child in node.get_children():
        count += _count_collision_nodes(child)
    return count


func _vector3(values: Array) -> Vector3:
    return Vector3(float(values[0]), float(values[1]), float(values[2]))


func _failure(message: String) -> Dictionary:
    return {"ok": false, "error": message}
