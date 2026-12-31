//! The way to the mod: it writes its state in its storage file, and it reads orders from the VISE mailbox.
//! No memory, no save file, no game file.

use serde_json::{json, Map, Value};
use std::path::{Path, PathBuf};
use std::time::{Duration, SystemTime, UNIX_EPOCH};

/// The mod writes its state every 4 s, and at each change.
const ALIVE: Duration = Duration::from_secs(12);
/// The game looks at the mailbox every 0.2 s, and answers in its state.
const ANSWER: Duration = Duration::from_millis(1500);
const TRIES: usize = 4;

fn read(path: &Path) -> Option<Value> {
    for _ in 0..10 {
        let text = std::fs::read_to_string(path);
        if let Some(value) = text.as_ref().ok().and_then(|t| serde_json::from_str(t.trim_start_matches('\u{feff}')).ok()) {
            return Some(value);
        }
        if text.is_err_and(|e| e.kind() == std::io::ErrorKind::NotFound) {
            return None;
        }
        std::thread::sleep(Duration::from_millis(15)); // the game is writing it at this instant
    }
    None
}

/// The folders where the launcher may run the game from. `KIFFEURS_GAME_DIR` gives another one, for the tests.
fn game_dirs() -> Vec<PathBuf> {
    if let Some(dir) = std::env::var_os("KIFFEURS_GAME_DIR") {
        return vec![dir.into()];
    }
    let mut dirs = Vec::new();
    if let Some(config) = std::env::var_os("APPDATA").and_then(|a| read(&Path::new(&a).join(r"app.tequila.launcher\launcher-config.json"))) {
        dirs.extend(config["paths"]["larpExe"].as_str().and_then(|exe| Path::new(exe).parent()).map(PathBuf::from));
    }
    if let Some(dir) = std::env::current_exe().ok().as_deref().and_then(Path::parent) {
        dirs.push(dir.into()); // the app beside a portable launcher
    }
    dirs
}

/// Both engines of the launcher have their own packages.
fn installed() -> bool {
    game_dirs().iter().any(|d| [r"native\packages", "packages"].iter().any(|p| d.join(p).join(r"kiffeurs\vise.mod.json").is_file()))
}

const FEET_PACKS: [&str; 5] = ["stock", "clean", "deep", "sand", "dirty"];
const FEET_DIR: &str = r"mods\textures\kiffeurs_feet";

/// Game install folder (`data\ttdb`) reported by Tequila Launcher's `launcher-config.json`.
/// `KIFFEURS_TEQUILA_CONFIG` overrides the config path for tests; when `KIFFEURS_GAME_DIR` is set
/// without `KIFFEURS_TEQUILA_CONFIG`, returns `None` so isolated sandboxes/tests stay hermetic.
fn tequila_game_dir() -> Option<PathBuf> {
    let cfg_path = if let Some(p) = std::env::var_os("KIFFEURS_TEQUILA_CONFIG") {
        PathBuf::from(p)
    } else if std::env::var_os("KIFFEURS_GAME_DIR").is_some() {
        return None;
    } else {
        Path::new(&std::env::var_os("APPDATA")?).join(r"app.tequila.launcher\launcher-config.json")
    };
    let config = read(&cfg_path)?;
    let raw = config["paths"]["gameDir"].as_str()?.trim();
    if raw.is_empty() {
        return None;
    }
    let path = PathBuf::from(raw);
    if path.is_absolute() && path.join(r"data\ttdb").is_dir() {
        Some(path)
    } else {
        None
    }
}

/// Ensures `<launcher_root>\game-dir.txt` exists when `vise-textures.asi` is present, so non-VODKA
/// Tequila users launching `tequila.exe` directly (without `LARP_GAME_DIR`) still have `vise-textures`
/// find `data\ttdb`. Never overwrites an existing `game-dir.txt`.
fn ensure_game_dir_txt(engine: &Path) {
    if !engine.join(r"plugins\vise-textures.asi").is_file() {
        return;
    }
    let root = if engine.file_name().is_some_and(|n| n.eq_ignore_ascii_case("native")) {
        engine.parent().unwrap_or(engine)
    } else {
        engine
    };
    if engine.join(r"data\ttdb").is_dir() || root.join(r"data\ttdb").is_dir() {
        return;
    }
    if engine.join("game-dir.txt").is_file() || root.join("game-dir.txt").is_file() {
        return;
    }
    let Some(game_dir) = tequila_game_dir() else { return };
    let Some(text) = game_dir.to_str() else { return };
    let target = root.join("game-dir.txt");
    if let Ok(mut f) = std::fs::OpenOptions::new().write(true).create_new(true).open(&target) {
        use std::io::Write;
        if f.write_all(text.as_bytes()).is_err() {
            drop(f);
            let _ = std::fs::remove_file(&target);
        }
    }
}

/// All VISE engine roots (root and/or `native/`) under known launcher folders.
fn engine_dirs() -> Vec<PathBuf> {
    let mut out = Vec::new();
    for d in game_dirs() {
        for sub in [d.join("native"), d.clone()] {
            if (sub.join(r"plugins\vise-luau.asi").is_file() || sub.join(r"plugins\vise-textures.asi").is_file())
                && !out.contains(&sub)
            {
                out.push(sub);
            }
        }
    }
    out
}

/// Folder holding the pre-built `.dgtex` foot preset packs (`clean/`, `deep/`, `sand/`, `dirty/`).
fn textures_source_dir() -> Option<PathBuf> {
    if let Some(dir) = std::env::var_os("KIFFEURS_TEXTURES_DIR") {
        let p = PathBuf::from(dir);
        if p.is_dir() {
            return Some(p);
        }
    }
    if let Ok(exe) = std::env::current_exe() {
        if let Some(base) = exe.parent() {
            for rel in [
                PathBuf::from("textures"),
                PathBuf::from(r"mod\kiffeurs\textures"),
                PathBuf::from(r"..\..\..\mod\kiffeurs\textures"),
                PathBuf::from(r"..\..\mod\kiffeurs\textures"),
            ] {
                let p = base.join(rel);
                if p.join(r"clean\preset.json").is_file() {
                    return Some(p);
                }
            }
        }
    }
    for eng in engine_dirs() {
        let p = eng.join(r"packages\kiffeurs\textures");
        if p.join(r"clean\preset.json").is_file() {
            return Some(p);
        }
    }
    None
}

fn read_installed_preset(engine: &Path) -> String {
    let dir = engine.join(FEET_DIR);
    if !dir.is_dir() {
        return "stock".into();
    }
    if let Some(v) = read(&dir.join("preset.json")) {
        if let Some(p) = v["preset"].as_str() {
            if FEET_PACKS.contains(&p) {
                return p.into();
            }
        }
    }
    let has_dgtex = std::fs::read_dir(&dir)
        .ok()
        .is_some_and(|it| it.flatten().any(|e| e.path().extension().is_some_and(|x| x.eq_ignore_ascii_case("dgtex"))));
    if has_dgtex { "clean".into() } else { "stock".into() }
}

pub fn feet_status() -> Value {
    let engines = engine_dirs();
    let vise_textures = engines.iter().any(|e| e.join(r"plugins\vise-textures.asi").is_file());
    let active = engines
        .iter()
        .map(|e| read_installed_preset(e))
        .find(|p| p != "stock")
        .unwrap_or_else(|| "stock".into());
    let src = textures_source_dir();
    let available: Vec<&str> = FEET_PACKS
        .iter()
        .copied()
        .filter(|&p| p == "stock" || src.as_ref().is_some_and(|s| s.join(p).join("preset.json").is_file()))
        .collect();
    json!({
        "installed": active,
        "vise_textures": vise_textures,
        "available": available,
        "engines": engines.len(),
    })
}

fn copy_preset_dir(src: &Path, dst: &Path) -> Result<(), String> {
    let parent = dst.parent().ok_or("bad destination")?;
    std::fs::create_dir_all(parent).map_err(|e| e.to_string())?;
    let tmp = parent.join("kiffeurs_feet.tmp");
    let backup = parent.join("kiffeurs_feet.old");
    if tmp.exists() {
        let _ = std::fs::remove_dir_all(&tmp);
    }
    if backup.exists() {
        let _ = std::fs::remove_dir_all(&backup);
    }
    std::fs::create_dir_all(&tmp).map_err(|e| e.to_string())?;
    let mut copied = 0usize;
    for entry in std::fs::read_dir(src).map_err(|e| e.to_string())? {
        let entry = entry.map_err(|e| e.to_string())?;
        let path = entry.path();
        if path.is_file() {
            let name = entry.file_name();
            let ext = path.extension().and_then(|s| s.to_str()).unwrap_or("");
            if ext.eq_ignore_ascii_case("dgtex") || name == "preset.json" {
                std::fs::copy(&path, tmp.join(&name)).map_err(|e| e.to_string())?;
                if ext.eq_ignore_ascii_case("dgtex") {
                    copied += 1;
                }
            }
        }
    }
    if copied == 0 {
        let _ = std::fs::remove_dir_all(&tmp);
        return Err("empty_pack".into());
    }
    let had_dst = dst.exists();
    if had_dst {
        std::fs::rename(dst, &backup).map_err(|e| {
            let _ = std::fs::remove_dir_all(&tmp);
            e.to_string()
        })?;
    }
    if let Err(e) = std::fs::rename(&tmp, dst) {
        if had_dst {
            let _ = std::fs::rename(&backup, dst);
        }
        let _ = std::fs::remove_dir_all(&tmp);
        return Err(e.to_string());
    }
    if had_dst {
        let _ = std::fs::remove_dir_all(&backup);
    }
    Ok(())
}

/// Keeps `<engine>/scripts/.data/kiffeurs.json`'s `skin.pack` in sync when switching packs offline,
/// so the in-game O drawer always displays the true installed `.dgtex` pack on next launch.
fn sync_storage_pack(engine: &Path, preset: &str) {
    let path = engine.join(r"scripts\.data\kiffeurs.json");
    let mut root = if path.is_file() {
        match read(&path) {
            Some(Value::Object(m)) => m,
            _ => return, // avoid clobbering an unreadable or currently-being-written file
        }
    } else {
        Map::new()
    };
    let skin = root
        .entry("skin")
        .or_insert_with(|| Value::Object(Map::new()));
    if let Value::Object(skin_obj) = skin {
        skin_obj.insert("pack".into(), Value::String(preset.into()));
    } else {
        *skin = json!({ "pack": preset });
    }
    if let Some(parent) = path.parent() {
        let _ = std::fs::create_dir_all(parent);
    }
    let draft = path.with_extension("kiffeurs.tmp");
    if let Ok(bytes) = serde_json::to_vec_pretty(&Value::Object(root)) {
        if std::fs::write(&draft, bytes).is_ok() {
            if std::fs::rename(&draft, &path).is_err() {
                let _ = std::fs::remove_file(&draft);
            }
        }
    }
}

pub struct Game {
    pub storage: Option<PathBuf>,
    mailbox: PathBuf,
    /// One letter at a time: the mailbox holds only one.
    turn: tokio::sync::Mutex<()>,
}

impl Game {
    pub fn find() -> Self {
        // both engines of the launcher keep their own storage: the last one written is the one in use
        let storage = game_dirs().iter().flat_map(|d| [d.join(r"native\scripts\.data\kiffeurs.json"), d.join(r"scripts\.data\kiffeurs.json")])
            .filter_map(|p| Some((std::fs::metadata(&p).ok()?.modified().ok()?, p))).max().map(|(_, p)| p);
        let mailbox = std::env::var_os("KIFFEURS_MAILBOX").map(PathBuf::from)
            .or_else(|| Some(Path::new(&std::env::var_os("LOCALAPPDATA")?).join(r"VISE\custom_menu_cmd.json"))).unwrap_or_default();
        Self { storage, mailbox, turn: tokio::sync::Mutex::new(()) }
    }

    /// What the page shows: `live` is false when the game is closed or the mod is absent.
    pub fn look(&self) -> Value {
        let feet = feet_status();
        let file = Self::find().storage;
        let Some(path) = file.as_deref() else { return json!({ "live": false, "installed": installed(), "feet": feet }) }; // never played with the mod yet
        let fresh = std::fs::metadata(path).and_then(|m| m.modified()).is_ok_and(|t| t.elapsed().map_or(true, |age| age < ALIVE));
        let all = read(path).unwrap_or_default();
        json!({ "live": fresh && all["state"].is_object(), "installed": installed(), "feet": feet, "state": all["state"], "loves": all["loves"], "looks": all["looks"] })
    }

    /// Installs or removes the Kiffeurs `.dgtex` foot detail pack in every VISE engine directory.
    /// Touches only `<engine>/mods/textures/kiffeurs_feet/` — never any game file or other mod texture.
    pub fn set_feet_pack(&self, preset: &str) -> Result<Value, String> {
        if !FEET_PACKS.contains(&preset) {
            return Err(format!("unknown preset: {preset}"));
        }
        let engines = engine_dirs();
        if engines.is_empty() {
            return Err("no_game".into());
        }
        let is_live = self.look()["live"] == true;
        if preset == "stock" {
            for eng in &engines {
                let dst = eng.join(FEET_DIR);
                if dst.exists() {
                    std::fs::remove_dir_all(&dst).map_err(|e| e.to_string())?;
                }
                if !is_live {
                    sync_storage_pack(eng, preset);
                }
            }
            return Ok(feet_status());
        }
        let src = textures_source_dir().ok_or("no_packs")?.join(preset);
        if !src.join("preset.json").is_file() {
            return Err("missing_pack".into());
        }
        for eng in &engines {
            copy_preset_dir(&src, &eng.join(FEET_DIR))?;
            ensure_game_dir_txt(eng);
            if !is_live {
                sync_storage_pack(eng, preset);
            }
        }
        Ok(feet_status())
    }

    /// Puts one letter in the mailbox, and again until its number comes back as `ack`: the game can miss one.
    pub async fn send(&self, fields: &Map<String, Value>) -> Result<u64, String> {
        let _turn = self.turn.lock().await;
        let seq = SystemTime::now().duration_since(UNIX_EPOCH).map_or(0, |d| d.as_millis() as u64 % 1_000_000_000);
        let letter = letter(seq, fields)?;
        if let Some(dir) = self.mailbox.parent() {
            std::fs::create_dir_all(dir).map_err(|e| e.to_string())?;
        }
        for _ in 0..TRIES {
            self.post(&letter).await?;
            let start = tokio::time::Instant::now();
            while start.elapsed() < ANSWER {
                tokio::time::sleep(Duration::from_millis(60)).await;
                if self.look()["state"]["ack"] == seq {
                    return Ok(seq);
                }
            }
        }
        Err("no answer".into())
    }

    async fn post(&self, letter: &str) -> Result<(), String> {
        let draft = self.mailbox.with_extension("kiffeurs.tmp");
        std::fs::write(&draft, letter).map_err(|e| e.to_string())?;
        for _ in 0..40 {
            // the game may be reading it at this instant
            if std::fs::rename(&draft, &self.mailbox).is_ok() {
                return Ok(());
            }
            tokio::time::sleep(Duration::from_millis(20)).await;
        }
        let _ = std::fs::remove_file(&draft);
        Err("mailbox".into())
    }
}

/// `{"menu_id":"kiffeurs","k":"seq=12;toe=or;view=close"}`: known names, and plain words only.
pub fn letter(seq: u64, fields: &Map<String, Value>) -> Result<String, String> {
    const NAMES: [&str; 11] = ["toe", "nail", "ank", "ring", "hand", "shoe", "skin", "pack", "view", "zoom", "act"];
    let mut k = format!("seq={seq}");
    for (name, value) in fields {
        let word = value.as_str().filter(|w| !w.is_empty() && w.len() <= 40 && w.bytes().all(|b| b.is_ascii_alphanumeric() || b == b'_'));
        match word {
            Some(word) if NAMES.contains(&name.as_str()) => k += &format!(";{name}={word}"),
            _ => return Err(format!("not an order: {name}")),
        }
    }
    Ok(json!({ "menu_id": "kiffeurs", "k": k }).to_string())
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::sync::Mutex;

    static ENV_LOCK: Mutex<()> = Mutex::new(());

    struct EnvGuard {
        saved: Vec<(&'static str, Option<std::ffi::OsString>)>,
    }
    impl EnvGuard {
        fn new(keys: &[&'static str]) -> Self {
            Self {
                saved: keys.iter().map(|&k| (k, std::env::var_os(k))).collect(),
            }
        }
    }
    impl Drop for EnvGuard {
        fn drop(&mut self) {
            for (k, v) in &self.saved {
                match v {
                    Some(val) => std::env::set_var(k, val),
                    None => std::env::remove_var(k),
                }
            }
        }
    }

    #[test]
    fn a_letter_holds_only_plain_words() {
        let fields = |v: Value| v.as_object().unwrap().clone();
        let good = letter(7, &fields(json!({ "toe": "or", "nail": "carre_rouge", "skin": "clean", "pack": "deep", "view": "close" }))).unwrap();
        assert_eq!(serde_json::from_str::<Value>(&good).unwrap(), json!({ "menu_id": "kiffeurs", "k": "seq=7;nail=carre_rouge;pack=deep;skin=clean;toe=or;view=close" }));
        for bad in [json!({ "toe": "or;act=restore" }), json!({ "skin": "../etc" }), json!({ "toe": "" }), json!({ "save": "x" }), json!({ "toe": 3 })] {
            assert!(letter(7, &fields(bad)).is_err());
        }
    }

    #[test]
    fn installs_switches_and_removes_feet_dgtex_packs_safely() {
        let _guard = ENV_LOCK.lock().unwrap_or_else(|e| e.into_inner());
        let _env = EnvGuard::new(&["KIFFEURS_GAME_DIR", "KIFFEURS_TEXTURES_DIR", "KIFFEURS_TEQUILA_CONFIG"]);
        let dir = std::env::temp_dir().join(format!("kiffeurs-feet-test-{}", std::process::id()));
        let _ = std::fs::remove_dir_all(&dir);
        let native_plugins = dir.join(r"native\plugins");
        let other_mod = dir.join(r"native\mods\textures\other_mod");
        let src = dir.join("pack_src");
        std::fs::create_dir_all(&native_plugins).unwrap();
        std::fs::create_dir_all(&other_mod).unwrap();
        std::fs::write(native_plugins.join("vise-luau.asi"), b"stub").unwrap();
        std::fs::write(native_plugins.join("vise-textures.asi"), b"stub").unwrap();
        std::fs::write(other_mod.join("keep_me.dgtex"), b"DGTX").unwrap();
        for p in ["clean", "dirty"] {
            let pd = src.join(p);
            std::fs::create_dir_all(&pd).unwrap();
            std::fs::write(pd.join("preset.json"), format!(r#"{{"preset":"{p}"}}"#)).unwrap();
            std::fs::write(pd.join("kiffeurs_lucia_feet_albedo.dgtex"), format!("DGTX_{p}")).unwrap();
        }
        std::env::remove_var("KIFFEURS_TEQUILA_CONFIG");
        std::env::set_var("KIFFEURS_GAME_DIR", &dir);
        std::env::set_var("KIFFEURS_TEXTURES_DIR", &src);

        let game = Game::find();
        let st0 = feet_status();
        assert_eq!(st0["installed"], "stock");
        assert_eq!(st0["vise_textures"], true);

        // Install 'clean' (offline: also syncs scripts/.data/kiffeurs.json skin.pack!)
        let st1 = game.set_feet_pack("clean").unwrap();
        assert_eq!(st1["installed"], "clean");
        assert_eq!(std::fs::read_to_string(dir.join(r"native\mods\textures\kiffeurs_feet\kiffeurs_lucia_feet_albedo.dgtex")).unwrap(), "DGTX_clean");
        assert_eq!(read(&dir.join(r"native\scripts\.data\kiffeurs.json")).unwrap()["skin"]["pack"], "clean");

        // Switch to 'dirty' (preserves existing storage fields and leaves no .tmp/.old behind)
        std::fs::write(dir.join(r"native\scripts\.data\kiffeurs.json"), r#"{"settings":{"lang":"en"},"skin":{"want":"glow","pack":"clean"}}"#).unwrap();
        let st2 = game.set_feet_pack("dirty").unwrap();
        assert_eq!(st2["installed"], "dirty");
        assert_eq!(std::fs::read_to_string(dir.join(r"native\mods\textures\kiffeurs_feet\kiffeurs_lucia_feet_albedo.dgtex")).unwrap(), "DGTX_dirty");
        assert!(!dir.join(r"native\mods\textures\kiffeurs_feet.old").exists());
        assert!(!dir.join(r"native\mods\textures\kiffeurs_feet.tmp").exists());
        let saved = read(&dir.join(r"native\scripts\.data\kiffeurs.json")).unwrap();
        assert_eq!(saved["settings"]["lang"], "en");
        assert_eq!(saved["skin"]["want"], "glow");
        assert_eq!(saved["skin"]["pack"], "dirty");

        // Remove back to 'stock' — must keep other_mod untouched and sync storage to "stock"!
        let st3 = game.set_feet_pack("stock").unwrap();
        assert_eq!(st3["installed"], "stock");
        assert!(!dir.join(r"native\mods\textures\kiffeurs_feet").exists());
        assert!(other_mod.join("keep_me.dgtex").is_file());
        assert_eq!(read(&dir.join(r"native\scripts\.data\kiffeurs.json")).unwrap()["skin"]["pack"], "stock");

        // Reject unknown / path traversal presets
        assert!(game.set_feet_pack("../evil").is_err());
        assert!(game.set_feet_pack("bogus").is_err());

        std::fs::remove_dir_all(&dir).unwrap();
    }

    #[test]
    fn writes_game_dir_txt_from_tequila_config_only_when_missing_and_valid() {
        let _guard = ENV_LOCK.lock().unwrap_or_else(|e| e.into_inner());
        let _env = EnvGuard::new(&["KIFFEURS_GAME_DIR", "KIFFEURS_TEXTURES_DIR", "KIFFEURS_TEQUILA_CONFIG"]);
        let dir = std::env::temp_dir().join(format!("kiffeurs-gd-test-{}", std::process::id()));
        let _ = std::fs::remove_dir_all(&dir);
        let launcher = dir.join("tequila");
        let native_plugins = launcher.join(r"native\plugins");
        let src = dir.join("pack_src");
        let fake_game = dir.join("game");
        let cfg = dir.join("launcher-config.json");
        std::fs::create_dir_all(&native_plugins).unwrap();
        std::fs::write(native_plugins.join("vise-luau.asi"), b"stub").unwrap();
        std::fs::write(native_plugins.join("vise-textures.asi"), b"stub").unwrap();
        let clean_src = src.join("clean");
        std::fs::create_dir_all(&clean_src).unwrap();
        std::fs::write(clean_src.join("preset.json"), r#"{"preset":"clean"}"#).unwrap();
        std::fs::write(clean_src.join("kiffeurs_lucia_feet_albedo.dgtex"), b"DGTX").unwrap();

        std::env::set_var("KIFFEURS_GAME_DIR", &launcher);
        std::env::set_var("KIFFEURS_TEXTURES_DIR", &src);
        std::env::set_var("KIFFEURS_TEQUILA_CONFIG", &cfg);

        // Case 1: gameDir lacks data\ttdb -> must NOT write game-dir.txt
        std::fs::create_dir_all(&fake_game).unwrap();
        std::fs::write(&cfg, json!({ "paths": { "gameDir": fake_game.to_str().unwrap() } }).to_string()).unwrap();
        let game = Game::find();
        game.set_feet_pack("clean").unwrap();
        assert!(!launcher.join("game-dir.txt").exists());

        // Case 1b: drive-relative or root-relative paths are NOT absolute -> must NOT write
        for bad in ["C:rel\\game", "\\rel\\game", "rel\\game"] {
            std::fs::write(&cfg, json!({ "paths": { "gameDir": bad } }).to_string()).unwrap();
            game.set_feet_pack("clean").unwrap();
            assert!(!launcher.join("game-dir.txt").exists());
        }

        // Case 2: data\ttdb exists -> writes UTF-8 (no BOM) <launcher>\game-dir.txt
        std::fs::create_dir_all(fake_game.join(r"data\ttdb")).unwrap();
        std::fs::write(&cfg, json!({ "paths": { "gameDir": fake_game.to_str().unwrap() } }).to_string()).unwrap();
        game.set_feet_pack("clean").unwrap();
        let gd = launcher.join("game-dir.txt");
        assert!(gd.is_file());
        let bytes = std::fs::read(&gd).unwrap();
        assert!(!bytes.starts_with(&[0xEF, 0xBB, 0xBF]));
        assert_eq!(String::from_utf8(bytes).unwrap(), fake_game.to_str().unwrap());

        // Case 3: existing game-dir.txt must NEVER be overwritten, nor deleted on stock reset
        std::fs::write(&gd, "Z:\\custom\\game").unwrap();
        game.set_feet_pack("clean").unwrap();
        assert_eq!(std::fs::read_to_string(&gd).unwrap(), "Z:\\custom\\game");
        game.set_feet_pack("stock").unwrap();
        assert_eq!(std::fs::read_to_string(&gd).unwrap(), "Z:\\custom\\game");

        // Case 4: if only native\game-dir.txt exists and root has NO vise-textures, root game-dir.txt is skipped;
        // once root ALSO has vise-textures.asi, root game-dir.txt IS written so root engine works too.
        std::fs::remove_file(&gd).unwrap();
        std::fs::write(launcher.join(r"native\game-dir.txt"), "Z:\\native\\only").unwrap();
        game.set_feet_pack("clean").unwrap();
        assert!(!gd.exists());
        let root_plugins = launcher.join("plugins");
        std::fs::create_dir_all(&root_plugins).unwrap();
        std::fs::write(root_plugins.join("vise-textures.asi"), b"stub").unwrap();
        game.set_feet_pack("clean").unwrap();
        assert_eq!(std::fs::read_to_string(&gd).unwrap(), fake_game.to_str().unwrap());
        assert_eq!(std::fs::read_to_string(launcher.join(r"native\game-dir.txt")).unwrap(), "Z:\\native\\only");

        std::fs::remove_dir_all(&dir).unwrap();
    }

    #[test]
    fn sends_again_until_the_game_answers() {
        let _guard = ENV_LOCK.lock().unwrap_or_else(|e| e.into_inner());
        let _env = EnvGuard::new(&["KIFFEURS_GAME_DIR", "KIFFEURS_MAILBOX"]);
        let dir = std::env::temp_dir().join(format!("kiffeurs-test-{}", std::process::id()));
        let data = dir.join(r"native\scripts\.data");
        std::fs::create_dir_all(&data).unwrap();
        std::env::set_var("KIFFEURS_GAME_DIR", &dir);
        std::env::set_var("KIFFEURS_MAILBOX", dir.join("mail.json"));
        let game = Game::find();
        assert_eq!(game.look()["installed"], false);
        let package = dir.join(r"packages\kiffeurs");
        std::fs::create_dir_all(&package).unwrap();
        std::fs::write(package.join("vise.mod.json"), "{}").unwrap();
        assert_eq!((game.look()["installed"].as_bool(), game.look()["live"].as_bool()), (Some(true), Some(false))); // installed, never played
        std::fs::remove_dir_all(&package).unwrap();
        std::fs::write(data.join("kiffeurs.json"), r#"{"state":{"ack":1},"loves":{}}"#).unwrap();
        assert_eq!((game.look()["installed"].as_bool(), game.look()["live"].as_bool()), (Some(false), Some(true))); // removed: the storage stays
        // a game that misses the first letter, and answers the next one
        let (mail, state) = (dir.join("mail.json"), data.join("kiffeurs.json"));
        let fake = std::thread::spawn(move || {
            let wait = || loop {
                if let Some(v) = read(&mail) { std::fs::remove_file(&mail).unwrap(); return v["k"].as_str().unwrap().to_string(); }
                std::thread::sleep(Duration::from_millis(5));
            };
            let (first, second) = (wait(), wait());
            let seq = second.strip_prefix("seq=").and_then(|k| k.strip_suffix(";toe=or")).unwrap();
            std::fs::write(state, format!(r#"{{"state":{{"ack":{seq}}}}}"#)).unwrap();
            (first, second)
        });
        tauri::async_runtime::block_on(game.send(json!({ "toe": "or" }).as_object().unwrap())).unwrap();
        let (first, second) = fake.join().unwrap();
        assert_eq!(first, second); // the same number: a game that had read it does not do it twice
        std::fs::remove_dir_all(&dir).unwrap();
    }
}
