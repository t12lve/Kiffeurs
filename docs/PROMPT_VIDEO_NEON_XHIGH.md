# Prompt Motion Design — KiFFEURS Official Launch Film (For Gemini Neon Extra High)

> **Usage :** Copier-coller intégralement le bloc ci-dessous dans une session **Gemini Neon (XHigh)** au sein du workspace `d:\Kiffeur`.  
> **Langue de la vidéo :** 100 % **Anglais** (ciblage international).  
> **Modèles & outils autorisés :** **Nano Banana 3** (`image-generator` / `gemini-nano-banana-3`) autorisé pour les backplates éditoriales luxe, matières macro et transitions ; **Blender 5.3 CLI** disponible pour les turntables 3D des vrais bijoux (`outils/bijoux.py`) ; pipeline de rendu déterministe `1920×1080 @ 60 fps CFR` (même standard d'exigence que `D:\ShutterSix\launch-film`).

---

```markdown
# MISSION: PRODUCE THE OFFICIAL ENGLISH LAUNCH FILM FOR "KiFFEURS" (GTA VI PC)

You are directing, engineering, and rendering the official international launch film (**100% in English**) for **KiFFEURS** (`d:\Kiffeur`) — the luxury pedicure, manicure, and 29-piece custom 3D foot-jewelry suite for Lucia in GTA VI PC, featuring an in-game `F11` drawer, floor-level Boudoir cameras, and a Rust/Tauri second-screen desktop app with 4K ShutterSix DLSS 5 integration.

**Nano Banana 3 (`image-generator`) is explicitly authorized** to generate high-fashion editorial backplates, macro lacquer/velvet textures, and atmospheric Vice City lighting plates — while every functional proof (UI, 3D jewels, in-game shots) MUST come from the real repository assets in `d:\Kiffeur`.

---

## 1. CREATIVE DIRECTION & TONE: "IF YOU KNOW, YOU KNOW" (ZERO KINKSHAME, PURE CRAFTSMANSHIP)

- **The Core Joke & Flex:** Everyone knows *why* this mod exists. Instead of hiding behind awkward excuses OR turning sleazy, the film leans into **deadpan high-fashion luxury jewelry advertising** (think *Cartier / Saint Laurent Night Campaign meets Vice City Golden Hour*) paired with a cheeky, self-aware wink to fellow connoisseurs.
- **Tasteful & Suggestive, Never Explicit:** Playful, sensual, unapologetic, zero kinkshame, zero nudity, zero cheap neon trainer aesthetics. We treat a second-toe ring and a 22-bell ankle payal like Swiss horology.
- **The Cultural Hook (Must open the film):** Teach the international audience what **"Kiffeur"** means in French street slang — from *kiffer* (to savor, relish, enjoy intensely without apology): literally, an **"ENJOYER"** / **"CONNOISSEUR"**.
- **Visual Palette & Typography:**
  - Deep Obsidian Velvet (`#0C0A0E`), Glossy Worship Crimson (`#B3141E`), 18k Fetish Gold (`#D9A62E`), Vice Dusk Fuchsia Rim (`#BF0F99`), Warm Travertine Cream (`#EFECE6`).
  - Official Brand Assets: `marque/logo.png`, `marque/pied.png`, `marque/mot.png` (note the signature red-painted fingernail dot on the `i` of `KiFFEURS`), and `marque/fonts/Archivo.woff2` paired with a sharp high-contrast editorial serif italic for dictionary definitions and catalogue whispers.
  - **NO corner watermark inside the video** (corner watermarks are strictly for static screenshots).

---

## 2. VERIFIED PROJECT FACTS & REPOSITORY ASSETS (DO NOT INVENT FEATURES)

Use ONLY verified numbers and real English catalogue copy from `d:\Kiffeur\donnees\catalogue.json`:
- **20 Toe Polishes:** *Bare Morning*, *Worship Red* ("The classic that makes eyes drop."), *Fetish Gold* ("Treasure, right at floor level."), *Crumpled Sheets* ("Clean, crisp, not that innocent."), *Latex Black* ("Glossy. Bossy. On your knees."), *Forbidden Fuchsia*, *Pink Confession* ("Say it: you looked.")…
- **29 Original 3D Jewels Sculpted in Blender (`outils/bijoux.py`):**
  - **23 Custom Toe Rings** pinned to `Toe10` & `Toe20` (1st, 2nd & 3rd toes): *Crown* ("His Majesty the big toe."), *Serpent*, *Three Rubies* ("One for each wish. Say please."), *Beating Heart* ("Put your ear to it. Lower."), *Solitaire*, *Spiral*, *Eternity*, *Blossom*, *Moon*, *The Cage*, *Prayer Beads*, *Little Bells*, *Laurel*… plus 8 multi-toe arrangements up to 6 rings at once (*The Hoard*: "Six rings. Not one second of regret.").
  - **6 Custom Ankle Chains & Cuffs** pinned to `Calf`: *Fine Chain*, *Heart Chain*, *String of Pearls*, *Charms* ("Seven keepsakes. You want to be the eighth."), *Payal* ("Twenty-two bells. No secrets."), *Ankle Cuff* ("Black, studded, closed. She has the key.") — plus 6 unlocked Rockstar outfit anklets (**12 anklets total**).
- **34 Matching Manicures:** *Red Stiletto*, *Feline Roses* ("She purrs. Sometimes she claws."), *Tiger French*, *Black Chrome* ("Your reflection, at her feet."), *Lace*, *French Kiss*…
- **13 One-Click Signature Looks (+ Custom Saved Looks & `Surprise Me`):** *Foot Cult* ("Red, chain, knees."), *Lady of the House* ("Latex black and studs. Ask permission."), *The Barefoot Bride*, *Vice Beach*, *Candy Shop*, *Fuchsia Neon*, *Wildcat*, *Ice Queen*, *The Captive*, *Boudoir*, *Jingle*.
- **Smart Barefoot & Story-Safe Engineering:**
  - Choosing a toe ring automatically slips Lucia's shoes off (rings never float inside heels); choosing an anklet leaves shoes untouched; `"All as before"` restores her exact original outfit hash.
  - **100% Save-Safe:** Zero memory patching, zero writes to GTA VI `.sav` files (reapplies in `0.8 s` after loads, outfit swaps, or hospital respawns; uninstall anytime cleanly). Never overwrites the court ankle monitor. Waits politely in cars or while playing as Jason.
- **Boudoir Camera & Second-Screen Ecosystem:**
  - In-game `F11` (or `LB + D-pad Down`) drawer + **8 inspection angles** (6 floor-level foot views + 2 hand views), smart `×1 / ×1.5 / ×2` zoom (reframes onto a single foot above `×1`), warm **Soft Lamp**, and **Foot Tap**.
  - **`Kiffeurs.exe` (Rust + Tauri 2)** second-screen companion app with live interactive preview and **1-click 4K capture via ShutterSix's local pipe (with optional DLSS 5 Neural Rendering)** or standalone window capture.

### Key Source Files Available in `d:\Kiffeur`
- Catalogue & real quotes: `donnees/catalogue.json`
- Procedural Blender 5.3 jewel generator (use it to render crisp 60 fps Cycles macro turntables on dark velvet/alpha!): `outils/bijoux.py` & `docs/bijoux_blender.png`
- Real UI & Companion App: `docs/app.png`, `companion/ui/` (can be rendered or animated deterministically at 4K!), `docs/tiroir.jpg`, `essai/captures/tir_1.jpg`, `essai/captures/tir_2.jpg`
- Real In-Game Captures: `docs/photo_mariee.jpg`, `essai/captures/ecran.jpg`, `essai/captures/an2.jpg`, `essai/captures/an6.jpg`, `essai/captures/ank4.jpg`, `essai/captures/main_fingers.jpg`

---

## 3. TARGET FILM STRUCTURE (~52–58s, `1920×1080`, `60 fps` CFR, Beat-Locked)

### ACT I — THE DICTIONARY WINK (`0:00 – 0:08`)
- `0:00–0:03` — Pitch-black obsidian screen. Warm vinyl crackle + deep sub-bass pulse. Crisp ivory editorial typography types in like a luxury dictionary entry:
  **`kif·feur`** `/ki.fœʁ/` *(French slang, n.)*  
  *1. Literally: an **Enjoyer**.*  
  *2. A connoisseur of the finer details.*
- `0:03–0:05.5` — A beat pause. A third line fades in with razor-sharp comedic timing:  
  *3. …Say it. You looked.*
- `0:05.5–0:08` — **THE DROP.** A single glossy crimson drop of nail lacquer (Nano Banana 3 macro plate + procedural specular sweep) lands onto the stem of the letter **`i`**, forming the official **`KiFFEURS`** wordmark as warm golden rim light reveals `FOR THOSE WHO KNOW.`

### ACT II — REAL ENGINEERING FOR UNAPOLOGETIC TASTE (`0:08 – 0:18`)
- Fast, rhythmic kinetic typography cut on the beat against dark velvet & Vice City dusk bokeh (Nano Banana 3 atmospheric backplates + real in-game framing from `essai/captures/ecran.jpg` & `docs/photo_mariee.jpg`):
  - *"SOMEONE WAS GOING TO BUILD IT."*
  - *"WE DECIDED IT DESERVED REAL ENGINEERING."*
- Split-screen kinetic counter roll: **`20` TOE POLISHES** · **`34` MANICURES** · **`13` SIGNATURE LOOKS**.
- Colour swatches from `donnees/catalogue.json` snap across screen with their authentic English whispers:
  - `#B3141E` **WORSHIP RED** — *"The classic that makes eyes drop."*
  - `#B8975A` **FETISH GOLD** — *"Treasure, right at floor level."*
  - `#141416` **LATEX BLACK** — *"Glossy. Bossy. On your knees."*
  - `#C03670` **PINK CONFESSION** — *"Say it: you looked."*

### ACT III — THE JEWELER'S BENCH: 29 ORIGINAL BLENDER MODELS (`0:18 – 0:30`)
- Transition into a luxury dark-velvet macro showcase. Render real 3D turntables directly from `outils/bijoux.py` in Blender 5.3 (gold & silver PBR speculars, shallow DoF) paired with real close-up proofs on Lucia (`an2.jpg`, `an6.jpg`, `ank4.jpg`):
  - Hero macro spins of *Crown*, *Serpent*, *Three Rubies*, *Beating Heart*, and the *22-Bell Payal*.
  - Kinetic callouts: **`29` CUSTOM 3D JEWELS** · **PINNED TO HER BONES** · **WALKS WITHOUT A FLINCH**.
  - Quick cheeky rule card: **RING ON -> SHOES OFF.** *(Because floating rings in stilettos would be a crime.)*

### ACT IV — BOUDOIR CAM, SECOND SCREEN & 4K DLSS 5 (`0:30 – 0:41`)
- Smooth parallax showcase of the dual interface:
  1. In-game **`F11` Drawer** (`tir_1.jpg` / `tir_2.jpg`) cycling **`8` BOUDOIR ANGLES** (`GROUND LEVEL` · `CLOSE` · `HEELS` · `HANDS`), **`×2` SMART ZOOM**, and **`SOFT LAMP`** turning night shadows into warm golden skin.
  2. **`Kiffeurs.exe` Desktop Companion** (`docs/app.png` / live UI component) clicking *Foot Cult* -> instant sync badge -> clicking **`TAKE PHOTO`** -> shutter flash into full-bleed 4K capture (`photo_mariee.jpg`) with **`SHUTTERSIX 4K · DLSS 5 READY`**.

### ACT V — CALM VELVET FEATURE CARDS & END SLATE (`0:41 – 0:54`)
- Music resolves into a warm, intimate late-night Rhodes/synth pad (like ShutterSix's calm outro cards, 0.4s crossfades, steady left-aligned Swiss grid, zero frantic cuts):
  - Card 1: `20 POLISHES / 34 MANICURES / 13 SIGNATURE LOOKS`
  - Card 2: `29 BLENDER-SCULPTED JEWELS / 23 TOE RINGS / 6 ANKLE CHAINS`
  - Card 3: `8 BOUDOIR ANGLES / ×2 SMART ZOOM / SOFT LAMP & FOOT TAP`
  - Card 4: `TAURI 2 DESKTOP APP / SHUTTERSIX PIPE / 4K DLSS 5 CAPTURE`
  - Card 5: `ZERO SAVE POLLUTION / ZERO MEMORY PATCHING / RESPECTS THE STORY`
- **Final Hero Lock (`2.0 s`, holding completely still for the last `1.0 s`):**
  Official **`KiFFEURS`** logo centered over deep obsidian velvet, crimson nail dot gleaming once:
  `OPEN SOURCE · OFFLINE SINGLE-PLAYER · ZERO JUDGMENT`  
  *`For the enjoyers.`*

---

## 4. TECHNICAL & QUALITY GATES (NON-NEGOTIABLE)

1. **Deterministic Frame Clock:** `1920×1080`, `60/1` CFR, H.264 High (`-crf 16 -pix_fmt yuv420p -movflags +faststart`). Zero `Math.random()`, zero wall-clock `Date.now()`, zero CSS async transitions — every frame `f` must render identically on reload.
2. **Typography & Motion Hygiene:** Preload `Archivo.woff2` before frame 0; use integer/rounded transforms or WebGL/Canvas subpixel AA so slow drifts never judder; max 2 concurrent type sizes per shot; WCAG-clean contrast on every card.
3. **Audio Mastering:** Beat-mapped electronic / late-night Vice lounge groove (`~110–122 BPM`), major cuts locked within `±1 frame` of beat grid, subtle tactile foley (lacquer glass clink, tiny silver payal bell shimmer, camera shutter click), mastered to **`-14.0 LUFS` / `-1.2 dBTP`**.
4. **Visual Verification Before Delivery:** Extract a 36-frame contact sheet across all 5 acts + run automated frame-diff / black-frame / audio-sync checks, inspect the contact sheet visually via `read_file` to verify zero clipped text, zero broken anatomy, and razor-sharp layout, then deliver `launch-film/kiffeurs_launch_1080p60.mp4` + `launch-film/STORYBOARD.md`.
```
