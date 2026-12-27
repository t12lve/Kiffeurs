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
        let file = Self::find().storage;
        let Some(path) = file.as_deref() else { return json!({ "live": false, "installed": installed() }) }; // never played with the mod yet
        let fresh = std::fs::metadata(path).and_then(|m| m.modified()).is_ok_and(|t| t.elapsed().map_or(true, |age| age < ALIVE));
        let all = read(path).unwrap_or_default();
        json!({ "live": fresh && all["state"].is_object(), "installed": installed(), "state": all["state"], "loves": all["loves"], "looks": all["looks"] })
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
    const NAMES: [&str; 8] = ["toe", "ank", "ring", "hand", "shoe", "view", "zoom", "act"];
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

    #[test]
    fn a_letter_holds_only_plain_words() {
        let fields = |v: Value| v.as_object().unwrap().clone();
        let good = letter(7, &fields(json!({ "toe": "or", "view": "close" }))).unwrap();
        assert_eq!(serde_json::from_str::<Value>(&good).unwrap(), json!({ "menu_id": "kiffeurs", "k": "seq=7;toe=or;view=close" }));
        for bad in [json!({ "toe": "or;act=restore" }), json!({ "toe": "" }), json!({ "save": "x" }), json!({ "toe": 3 })] {
            assert!(letter(7, &fields(bad)).is_err());
        }
    }

    #[test]
    fn sends_again_until_the_game_answers() {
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
