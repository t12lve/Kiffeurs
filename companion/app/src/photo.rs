//! A picture of the game: through the ShutterSix mod when it is there (with or without DLSS 5), else a picture of the window.
//! The pipe client is a short form of the one of ShutterSix Companion, by the same author (GPL-3.0-or-later).

use serde_json::{json, Value};
use std::path::PathBuf;
use std::time::Duration;
use tokio::io::{AsyncBufReadExt, AsyncWriteExt, BufReader};
use tokio::net::windows::named_pipe::ClientOptions;
use tokio::time::{sleep, timeout, Instant};
use windows::core::BOOL;
use windows::Win32::Foundation::{CloseHandle, HWND, LPARAM, RECT};
use windows::Win32::Graphics::Gdi::*;
use windows::Win32::Storage::Xps::{PrintWindow, PRINT_WINDOW_FLAGS};
use windows::Win32::System::SystemInformation::GetLocalTime;
use windows::Win32::System::Threading::{OpenProcess, QueryFullProcessImageNameW, PROCESS_NAME_WIN32, PROCESS_QUERY_LIMITED_INFORMATION};
use windows::Win32::UI::HiDpi::{SetThreadDpiAwarenessContext, DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2};
use windows::Win32::UI::WindowsAndMessaging::*;

/// One request to ShutterSix. `None`: it is not there, it is busy, or it said no.
pub async fn shutter(cmd: &str, args: Value, patience: Duration) -> Result<Value, String> {
    let start = Instant::now();
    let pipe = loop {
        match ClientOptions::new().open(r"\\.\pipe\ShutterSix_MCP_v1") {
            Ok(pipe) => break pipe,
            Err(e) if e.raw_os_error() == Some(231) && start.elapsed() < Duration::from_millis(1500) => sleep(Duration::from_millis(25)).await, // busy with another program
            Err(e) if e.raw_os_error() == Some(2) && start.elapsed() < Duration::from_millis(150) => sleep(Duration::from_millis(15)).await, // between two clients
            Err(e) => return Err(e.to_string()),
        }
    };
    let talk = async {
        let mut pipe = BufReader::new(pipe);
        pipe.write_all(format!("{}\n", json!({ "id": 1, "cmd": cmd, "args": args })).as_bytes()).await?;
        let mut line = String::new();
        pipe.read_line(&mut line).await?;
        std::io::Result::Ok(line)
    };
    let line = timeout(patience, talk).await.map_err(|_| "timeout".to_string())?.map_err(|e| e.to_string())?;
    let mut reply: Value = serde_json::from_str(&line).map_err(|e| e.to_string())?;
    if reply["ok"] == true {
        return Ok(reply["data"].take());
    }
    let why = [&reply["error"], &reply["data"]["error"]].into_iter().find_map(Value::as_str).unwrap_or("refused").to_string();
    Err(why)
}

/// What ShutterSix can do now: "off", "camera" (no picture through it) or "full".
pub async fn studio() -> Value {
    match shutter("ping", json!({}), Duration::from_secs(2)).await {
        Ok(p) => json!({ "photo": p["pipe_active"] == true, "nr": p["nr_detected"] == true }),
        Err(_) => json!({ "photo": false, "nr": false }),
    }
}

pub async fn take(nr: bool, folder: PathBuf) -> Result<Value, String> {
    if studio().await["photo"] == true {
        // the DLSS 5 choice of ShutterSix is put back after the picture
        let before = shutter("get_state", json!({}), Duration::from_secs(4)).await?["dlss5"]["mode"].clone();
        let mode = if nr { "capture_only" } else { "off" };
        shutter("set_dlss5", json!({ "mode": mode }), Duration::from_secs(8)).await?;
        let written = std::fs::metadata(manifest()).and_then(|m| m.modified()).ok();
        let shot = shutter("capture_raw", json!({ "timeout_ms": 15000, "dual_nr": false }), Duration::from_secs(40)).await;
        if before.is_string() && before != mode {
            shutter("set_dlss5", json!({ "mode": before }), Duration::from_secs(8)).await?;
        }
        let mut shot = shot?;
        // a first picture can take 15 s to reach the disk: ShutterSix answers before, and writes this file at the end
        let start = Instant::now();
        while !shot["files_written"].is_array() {
            if start.elapsed() > Duration::from_secs(45) {
                return Err("timeout".into());
            }
            sleep(Duration::from_millis(200)).await;
            if std::fs::metadata(manifest()).and_then(|m| m.modified()).ok() != written {
                shot = std::fs::read(manifest()).ok().and_then(|b| serde_json::from_slice(&b).ok()).unwrap_or_default();
            }
        }
        let file = picture(&shot).ok_or("no_picture")?;
        return Ok(json!({ "file": file, "by": "shuttersix", "nr": nr }));
    }
    let file = tauri::async_runtime::spawn_blocking(move || window_picture(folder)).await.map_err(|e| e.to_string())??;
    Ok(json!({ "file": file, "by": "window", "nr": false }))
}

/// Where ShutterSix describes its last picture.
fn manifest() -> PathBuf {
    PathBuf::from(std::env::var_os("LOCALAPPDATA").unwrap_or_default()).join(r"ShutterSix\mcp_last_capture.json")
}

/// The PNG of a picture, else its first file, with its folder.
fn picture(shot: &Value) -> Option<PathBuf> {
    let files: Vec<&str> = shot["files_written"].as_array()?.iter().filter_map(Value::as_str).collect();
    let name = files.iter().find(|f| f.ends_with(".png")).or(files.first())?;
    Some(PathBuf::from(shot["directory"].as_str().unwrap_or_default()).join(name))
}

unsafe extern "system" fn find(window: HWND, out: LPARAM) -> BOOL {
    let mut pid = 0;
    let mut r = RECT::default();
    let mut name = [0u16; 512];
    let mut len = name.len() as u32;
    unsafe {
        GetWindowThreadProcessId(window, Some(&mut pid));
        let _ = GetClientRect(window, &mut r);
        if !IsWindowVisible(window).as_bool() || r.right < 600 {
            return true.into();
        }
        let Ok(process) = OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, false, pid) else { return true.into() };
        let known = QueryFullProcessImageNameW(process, PROCESS_NAME_WIN32, windows::core::PWSTR(name.as_mut_ptr()), &mut len).is_ok();
        let _ = CloseHandle(process);
        if known && String::from_utf16_lossy(&name[..len as usize]).to_lowercase().ends_with(r"\tequila.exe") {
            *(out.0 as *mut HWND) = window;
            return false.into();
        }
    }
    true.into()
}

fn window_picture(folder: PathBuf) -> Result<String, String> {
    unsafe {
        SetThreadDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2); // true pixels, whatever the scale of the screen
        let mut window = HWND::default();
        let _ = EnumWindows(Some(find), LPARAM(&mut window as *mut HWND as isize));
        if window.is_invalid() {
            return Err("no_window".into());
        }
        let mut r = RECT::default();
        GetClientRect(window, &mut r).map_err(|e| e.to_string())?;
        let (w, h) = (r.right, r.bottom);
        let screen = GetDC(None);
        let dc = CreateCompatibleDC(Some(screen));
        let bitmap = CreateCompatibleBitmap(screen, w, h);
        let old = SelectObject(dc, bitmap.into());
        let drawn = PrintWindow(window, dc, PRINT_WINDOW_FLAGS(3)).as_bool(); // the inside of the window, as the screen has it
        let mut info = BITMAPINFO { bmiHeader: BITMAPINFOHEADER { biSize: size_of::<BITMAPINFOHEADER>() as u32, biWidth: w, biHeight: -h, biPlanes: 1, biBitCount: 32, ..Default::default() }, ..Default::default() };
        let mut bgra = vec![0u8; (w * h * 4) as usize];
        SelectObject(dc, old);
        let lines = GetDIBits(dc, bitmap, 0, h as u32, Some(bgra.as_mut_ptr().cast()), &mut info, DIB_RGB_COLORS);
        let _ = DeleteObject(bitmap.into());
        let _ = DeleteDC(dc);
        ReleaseDC(None, screen);
        if !drawn || lines != h {
            return Err("no_picture".into());
        }
        let rgb: Vec<u8> = bgra.chunks_exact(4).flat_map(|p| [p[2], p[1], p[0]]).collect();
        if rgb.iter().all(|v| *v < 3) {
            return Err("black".into()); // exclusive full screen
        }
        std::fs::create_dir_all(&folder).map_err(|e| e.to_string())?;
        let t = GetLocalTime();
        let file = folder.join(format!("Kiffeurs_{}-{:02}-{:02}_{:02}-{:02}-{:02}-{:03}.png", t.wYear, t.wMonth, t.wDay, t.wHour, t.wMinute, t.wSecond, t.wMilliseconds));
        let mut png = png::Encoder::new(std::io::BufWriter::new(std::fs::File::create(&file).map_err(|e| e.to_string())?), w as u32, h as u32);
        png.set_color(png::ColorType::Rgb);
        png.write_header().and_then(|mut p| p.write_image_data(&rgb)).map_err(|e| e.to_string())?;
        Ok(file.to_string_lossy().into_owned())
    }
}

#[cfg(test)]
mod tests {
    #[test]
    fn the_picture_keeps_its_folder() {
        let shot = serde_json::json!({ "directory": r"C:\Photos\a", "files_written": ["s.exr", "s.png"] });
        assert_eq!(super::picture(&shot), Some(r"C:\Photos\a\s.png".into()));
        assert_eq!(super::picture(&serde_json::json!({ "files_written": [] })), None);
    }

    /// Needs the game on the screen: `cargo test -- --ignored`.
    #[test]
    #[ignore]
    fn the_window_of_the_game_makes_a_picture() {
        let folder = std::env::temp_dir().join(format!("kiffeurs-photo-{}", std::process::id()));
        let file = super::window_picture(folder).unwrap();
        println!("{file}");
        assert!(std::fs::metadata(file).unwrap().len() > 100_000);
    }
}
