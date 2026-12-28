fn main() {
    // Only these commands exist for the page. Each one is granted in capabilities/main.json.
    let commands = &["boot", "order", "photo", "settings", "open_photos", "feet_pack"];
    tauri_build::try_build(tauri_build::Attributes::new().app_manifest(tauri_build::AppManifest::new().commands(commands)))
        .expect("tauri build");
}
