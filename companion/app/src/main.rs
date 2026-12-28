// SPDX-License-Identifier: GPL-3.0-or-later
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

//! The Kiffeurs window: what the page may ask, and the watch on the game.

mod game;
mod photo;

use serde::{Deserialize, Serialize};
use serde_json::{json, Map, Value};
use std::path::{Path, PathBuf};
use std::sync::Mutex;
use std::time::Duration;
use tauri::{AppHandle, Emitter, Manager, State, WebviewUrl, WebviewWindowBuilder};
use tauri_plugin_window_state::StateFlags;

#[derive(Clone, Serialize, Deserialize)]
#[serde(default)]
struct Settings {
    lang: String,
    on_top: bool,
    nr: bool,
}

impl Default for Settings {
    fn default() -> Self {
        Self { lang: "fr".into(), on_top: false, nr: true }
    }
}

struct App {
    dir: PathBuf,
    photos: PathBuf,
    game: game::Game,
    settings: Mutex<Settings>,
    /// Folder of the last picture: ShutterSix has its own.
    last: Mutex<Option<PathBuf>>,
    seen: Mutex<Value>,
    /// One picture at a time.
    camera: tokio::sync::Mutex<()>,
}

#[tauri::command]
fn boot(app: State<'_, App>) -> Value {
    json!({ "settings": *app.settings.lock().unwrap(), "link": *app.seen.lock().unwrap(), "version": env!("CARGO_PKG_VERSION") })
}

#[tauri::command]
async fn order(app: State<'_, App>, fields: Map<String, Value>) -> Result<u64, String> {
    app.game.send(&fields).await
}

#[tauri::command]
async fn feet_pack(handle: AppHandle, app: State<'_, App>, preset: String) -> Result<Value, String> {
    let feet = app.game.set_feet_pack(&preset)?;
    let mut now = app.game.look();
    let live = now["live"] == true;
    if live {
        let mut fields = Map::new();
        fields.insert("pack".into(), Value::String(preset));
        let _ = app.game.send(&fields).await;
        now = app.game.look();
    }
    now["feet"] = feet.clone();
    *app.seen.lock().unwrap() = now.clone();
    let _ = handle.emit("link", now);
    Ok(json!({ "feet": feet, "restart_needed": live }))
}

#[tauri::command]
async fn photo(app: State<'_, App>, nr: bool) -> Result<Value, String> {
    let _turn = app.camera.lock().await;
    let shot = photo::take(nr, app.photos.clone()).await?;
    *app.last.lock().unwrap() = shot["file"].as_str().and_then(|f| Path::new(f).parent()).map(PathBuf::from);
    Ok(shot)
}

#[tauri::command]
fn settings(handle: AppHandle, app: State<'_, App>, set: Settings) -> Result<(), String> {
    let set = Settings { lang: if set.lang == "en" { "en".into() } else { "fr".into() }, ..set };
    if let Some(window) = handle.get_webview_window("main") {
        let _ = window.set_always_on_top(set.on_top);
    }
    let draft = app.dir.join("settings.tmp");
    std::fs::write(&draft, serde_json::to_string_pretty(&set).unwrap()).and_then(|()| std::fs::rename(&draft, app.dir.join("settings.json"))).map_err(|e| e.to_string())?;
    *app.settings.lock().unwrap() = set;
    Ok(())
}

#[tauri::command]
fn open_photos(app: State<'_, App>) -> Result<(), String> {
    let folder = app.last.lock().unwrap().clone().unwrap_or_else(|| app.photos.clone());
    std::fs::create_dir_all(&folder).map_err(|e| e.to_string())?;
    std::process::Command::new("explorer").arg(folder).spawn().map(|_| ()).map_err(|e| e.to_string())
}

/// Looks at the game, and tells the page when something changed. ShutterSix serves one program at a time: it is asked rarely.
async fn watch(app: AppHandle) {
    let mut studio = Value::Null;
    for turn in 0u64.. {
        let state = app.state::<App>();
        let mut now = state.game.look();
        if now["live"] != true {
            studio = Value::Null;
        } else if studio.is_null() || turn % 20 == 0 {
            if let Ok(_free) = state.camera.try_lock() {
                studio = photo::studio().await;
            }
        }
        now["studio"] = studio.clone();
        let before = std::mem::replace(&mut *state.seen.lock().unwrap(), now.clone());
        if before != now {
            let _ = app.emit("link", now);
        }
        tokio::time::sleep(Duration::from_millis(500)).await;
    }
}

fn main() {
    tauri::Builder::default()
        // a second start only shows the window of the first one
        .plugin(tauri_plugin_single_instance::init(|app, _, _| {
            if let Some(window) = app.get_webview_window("main") {
                let _ = window.unminimize();
                let _ = window.set_focus();
            }
        }))
        .invoke_handler(tauri::generate_handler![boot, order, photo, settings, open_photos, feet_pack])
        .setup(|app| {
            let own = std::env::var_os("KIFFEURS_DATA_DIR").map(PathBuf::from);
            let dir = own.clone().unwrap_or(app.path().data_dir()?.join("Kiffeurs"));
            let photos = own.as_ref().map_or(app.path().picture_dir()?.join("Kiffeurs"), |d| d.join("photos"));
            let cache = own.map_or(app.path().app_local_data_dir()?, |d| d.join("webview"));
            std::fs::create_dir_all(&dir)?;
            let settings: Settings = std::fs::read(dir.join("settings.json")).ok().and_then(|b| serde_json::from_slice(&b).ok()).unwrap_or_default();
            let on_top = settings.on_top;
            app.manage(App {
                photos,
                game: game::Game::find(),
                settings: Mutex::new(settings),
                last: Mutex::new(None),
                seen: Mutex::new(json!({ "live": false, "installed": true })),
                camera: tokio::sync::Mutex::new(()),
                dir: dir.clone(),
            });
            app.handle().plugin(
                tauri_plugin_window_state::Builder::default()
                    .with_filename(dir.join("window.json").to_string_lossy())
                    .with_state_flags(StateFlags::SIZE | StateFlags::POSITION | StateFlags::MAXIMIZED)
                    .build(),
            )?;
            WebviewWindowBuilder::new(app, "main", WebviewUrl::default())
                .title("Kiffeurs")
                .inner_size(1180.0, 820.0)
                .min_inner_size(900.0, 640.0)
                .background_color(tauri::window::Color(22, 24, 27, 255))
                .always_on_top(on_top)
                .data_directory(cache)
                .on_navigation(|url| url.scheme() == "tauri" || url.host_str() == Some("tauri.localhost"))
                .build()?;
            tauri::async_runtime::spawn(watch(app.handle().clone()));
            Ok(())
        })
        .run(tauri::generate_context!())
        .expect("the window could not open");
}
