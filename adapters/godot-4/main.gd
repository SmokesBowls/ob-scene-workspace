extends SceneTree

const REPORT_PREFIX := "OSP_GODOT_ADAPTER_REPORT="
const ERROR_PREFIX := "OSP_GODOT_ADAPTER_ERROR="


func _initialize() -> void:
    call_deferred("_run")


func _run() -> void:
    var arguments := _parse_arguments(OS.get_cmdline_user_args())
    var package_path: String = arguments.get("osp-path", "")
    var expected_raw_sha256: String = arguments.get("expected-raw-sha256", "")
    var gate_mode: bool = arguments.has("adapter-gate")
    var visual_proof: bool = arguments.has("visual-proof")
    if package_path.is_empty() or expected_raw_sha256.is_empty():
        _fail("--osp-path and --expected-raw-sha256 are required", gate_mode)
        return

    var loader_script = load("res://osp_loader.gd")
    if loader_script == null:
        _fail("trusted adapter loader script failed to load", gate_mode)
        return
    var loader = loader_script.new()
    var result: Dictionary = loader.load_package(package_path, expected_raw_sha256)
    if not result.get("ok", false):
        _fail(result.get("error", "adapter load failed"), gate_mode)
        return

    var scene_root: Node3D = result["root"]
    get_root().add_child(scene_root)
    var report: Dictionary = result["report"]

    if visual_proof:
        report["render"] = await _capture_render_metrics()
        if report["render"].get("error", "") != "":
            scene_root.free()
            _fail(report["render"]["error"], gate_mode)
            return

    print(REPORT_PREFIX + JSON.stringify(report))
    if gate_mode:
        scene_root.free()
        await process_frame
        quit(0)


func _capture_render_metrics() -> Dictionary:
    await process_frame
    await process_frame
    await process_frame
    await RenderingServer.frame_post_draw
    var viewport := get_root()
    var texture := viewport.get_texture()
    if texture == null:
        return {"error": "root viewport has no render texture"}
    var image := texture.get_image()
    if image == null or image.is_empty():
        return {"error": "root viewport produced an empty image"}

    var width := image.get_width()
    var height := image.get_height()
    var step_x := maxi(1, width / 80)
    var step_y := maxi(1, height / 45)
    var background := image.get_pixel(0, 0)
    var sampled_colors := {}
    var non_background_count := 0
    var sample_count := 0
    for y in range(0, height, step_y):
        for x in range(0, width, step_x):
            var color := image.get_pixel(x, y)
            sampled_colors[color.to_rgba32()] = true
            sample_count += 1
            var distance := Vector3(
                color.r - background.r,
                color.g - background.g,
                color.b - background.b
            ).length()
            if distance > 0.025:
                non_background_count += 1

    return {
        "width": width,
        "height": height,
        "sample_count": sample_count,
        "sampled_color_count": sampled_colors.size(),
        "non_background_sample_count": non_background_count,
    }


func _parse_arguments(values: PackedStringArray) -> Dictionary:
    var arguments := {}
    for value in values:
        if not value.begins_with("--"):
            continue
        var body := value.trim_prefix("--")
        var separator := body.find("=")
        if separator < 0:
            arguments[body] = true
        else:
            arguments[body.substr(0, separator)] = body.substr(separator + 1)
    return arguments


func _fail(message: String, gate_mode: bool) -> void:
    printerr(ERROR_PREFIX + message)
    if gate_mode:
        quit(1)
