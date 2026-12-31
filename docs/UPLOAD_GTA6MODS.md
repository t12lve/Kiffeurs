# KiFFEURS v1.2.0 — Mod Host Upload Kit (EN + FR, Copy-Paste Field by Field)

Calibrated for all 7 **ShutterSix** mod hosters — **gta6-mods.fr**, **gta6mods.site**, **ViceMods**, **LibertyCity.net**, **gta6modding.net**, **gtaviki.com**, and **gta6repo.com** — with zero bare URLs, official YouTube launch film ([Watch on YouTube](https://youtu.be/mwYJzYPtdhc)), 10-shot canonical gallery (`01`–`10`) + 3 verified v1.1.0 before/after boards (`promo/before_after/*.jpg`), and hoster-ready `v1.2.0` archives.

---

## 0. PER-HOSTER STRATEGY MATRIX (ShutterSix Playbook)

| Hoster | Archive / Download to Upload | Gallery to Upload | Video Field | Link Format | Automation / Sync |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **gta6-mods.fr** | `dist\Kiffeurs-v1.2.0-Installer.zip` | `promo/hook/01..10.jpg` + `promo/before_after/*.jpg` | [Watch on YouTube](https://youtu.be/mwYJzYPtdhc) | Rich text / HTML clickable links (`0` bare URLs) | Manual upload |
| **gta6mods.site** | `dist\Kiffeurs-v1.2.0-Installer.zip` *(auto-synced via OIDC)* | `promo/hook/01..10.jpg` + before/after where slots allow | [Watch on YouTube](https://youtu.be/mwYJzYPtdhc) | Markdown clickable links (`0` bare URLs) | GitHub Actions OIDC (`.gta6mods/mod.yml` `mod: 41`) |
| **ViceMods** | Evergreen link [GitHub Releases](https://github.com/t12lve/Kiffeurs/releases/latest) *(or `Kiffeurs-v1.2.0-Installer.zip`)* | `promo/hook/01..10.jpg` + before/after | [Watch on YouTube](https://youtu.be/mwYJzYPtdhc) | Markdown clickable links (`0` bare URLs) | Enable **GitHub Release Sync** → `t12lve/Kiffeurs` |
| **LibertyCity.net** | `dist\Kiffeurs-v1.2.0-Installer.zip` *(or `Kiffeurs.zip`)* | `promo/hook/01..10.jpg` + `promo/before_after/*.jpg` | [Watch on YouTube](https://www.youtube.com/watch?v=mwYJzYPtdhc) | Trix rich-text clickable links + YouTube embed | Can wire `LIBERTYCITY_AGENT_KEY` CI once file ID assigned |
| **gta6modding.net** | `dist\Kiffeurs-v1.2.0-Installer.zip` | `promo/hook/01..10.jpg` + `promo/before_after/*.jpg` | [Watch on YouTube](https://youtu.be/mwYJzYPtdhc) | BBCode `[URL=...]Label[/URL]` (`0` bare URLs) | Manual update |
| **gtaviki.com** | Evergreen link [GitHub Releases](https://github.com/t12lve/Kiffeurs/releases/latest) | Top `6/6` (`promo/hook/01..06.jpg`) + YouTube | [Watch on YouTube](https://youtu.be/mwYJzYPtdhc) | Markdown / HTML clickable links (`0` bare URLs) | Evergreen `/releases/latest` (no site sync) |
| **gta6repo.com** | Auto-sync from GitHub Release `v1.2.0` *(or `Kiffeurs-v1.2.0-Installer.zip`)* | `promo/hook/01..10.jpg` + `promo/before_after/*.jpg` + YouTube | [Watch on YouTube](https://youtu.be/mwYJzYPtdhc) | Markdown clickable links (`0` bare URLs) | `@t12lve` (**Verified Creator** + **GitHub Auto-Sync**) |

> **Why `Kiffeurs-v1.2.0-Installer.zip`?** Mod hosters reject raw `.exe` uploads (`.zip`/`.rar`/`.7z` only). Wrapping `Kiffeurs-Setup-v1.2.0.exe` + `LISEZMOI.txt` + `README.txt` + `LICENSE.txt` inside `Kiffeurs-v1.2.0-Installer.zip` gives players the guided Windows installer (which auto-detects Tequila/VISE, installs the mod, companion app, Start Menu shortcut, and offline EN/FR HTML guide) while staying smaller than the portable `Kiffeurs.zip`.

---

## 1. FORM FIELDS — QUICK COPY-PASTE

- **Mod Title (EN — `gta6mods.site`, `ViceMods`, `LibertyCity`, `gtaviki`, `gta6repo`):**
  `Kiffeurs — Lucia Pedicure, 12 3D Long Toenails, 29 Custom 3D Toe Rings & Anklets, Manicures & Companion App`
- **Titre du Mod (FR — `gta6-mods.fr`, `gta6modding.net`):**
  `Kiffeurs — Pédicure, 12 Ongles Longs 3D, 29 Bagues d'Orteil & Chaînes 3D, Manucures & App Compagnon pour Lucia`
- **Version:** `1.2.0`
- **YouTube Video (short):** `https://youtu.be/mwYJzYPtdhc`
- **YouTube Video (full, for strict validators):** `https://www.youtube.com/watch?v=mwYJzYPtdhc`
- **Category:** `Player` / `Character` / `Clothing & Accessories` *(or `Scripts & Tools` if accessories aren't listed)*
- **Mod Type:** `Script / VISE Package` *(or `Other`)*
- **Requires VISE?** **YES** (`VISE v1.2.0+` recommended for HD `.dgtex` foot texture packs on DirectStorage/Classic runners; `v1.0.1+` minimum for live modes on all runners including Tequila Native). *ReShade is NOT required. ShutterSix is optional (unlocks 4K DLSS 5 capture from the companion app).*
- **Tags:** `Lucia`, `Pedicure`, `Foot Detail`, `HD Textures`, `Jewelry`, `Toe Rings`, `Anklets`, `Manicure`, `Barefoot`, `Companion App`, `VISE`, `ShutterSix`

### `.gta6mods/mod.yml` Template (once your `mod:` ID is assigned on `gta6mods.site`)
```yaml
mod: <YOUR_MOD_ID>
name: "Kiffeurs — Lucia Pedicure, 29 Custom 3D Toe Rings & Anklets, Manicures & Companion App"
category: Player
```

---

## 2. FULL MOD DESCRIPTION — ENGLISH (Markdown · Clickable Links, 0 Bare URLs)
*Use directly on `gta6mods.site`, `ViceMods`, `gta6repo.com`, `gtaviki.com`. On `gta6-mods.fr` / `LibertyCity.net`, paste into the rich-text editor and keep the hyperlinks clickable.*

```markdown
Polish, 29 custom Blender-sculpted 3D toe rings & ankle chains, 34 matching manicures, bare feet, and a floor-level Boudoir camera for Lucia in GTA VI — driven from an in-game drawer (`O`) or a second-screen desktop companion app.

▶ **[Watch the Official Launch Film on YouTube (0:56)](https://youtu.be/mwYJzYPtdhc)** · **[Spin all 29 Jewels Live in 3D on the Website](https://t12lve.github.io/Kiffeurs/)** · **[GitHub Releases & Source Code](https://github.com/t12lve/Kiffeurs)**

### Wait — what does *"Kiffeur"* mean?
In French slang, *"kiffer"* means to genuinely savour and appreciate something without apology. A *"kiffeur"* is literally an **Enjoyer** — a connoisseur of the finer details. *If you know, you know.* 😉

Someone was going to build this mod eventually. We just decided fellow enjoyers deserved real engineering instead of `"No known kit"` errors, disappearing pieces, or corrupted story saves. **Zero judgment. Zero telemetry. Pure craftsmanship.**

### What's New in v1.2.0 — "3D Nails" Tab (12 Styles) & Mirror-Gloss `.dgtex`
- **New 9th tab `3D Nails` (`Ongles 3D`)** in both the in-game `O` drawer (**9 tabs** total, up from 8) and the `Kiffeurs.exe` companion app (**7 tabs**, renaming *Toes* to **Polish**).
- **12 custom-sculpted 3D long toenail sets** (**Square** & **Rounded** profiles, individually attached to all 10 toes) with uniform liquid-glass mirror-gloss reflections: *Classic French*, *Sky Blue French*, *Royal Blue French*, *Flower & Pearls*, *Glossy Wine*, *Coral Flower*, *Glossy Black*, *Nude Natural*, *Ruby Gloss*, *Rounded French*, *Soft Pink*, and *Pearl White*.
- **Mirror-gloss RT/SSR `.dgtex` reflections on vanilla fingernails & toenails:** dedicated `.dgtex` roughness/normal overrides (`mod/kiffeurs/textures/ongles/`) give all vanilla manicures and pedicures crisp liquid-glass salon reflections on DirectStorage/Classic runners.
- **Open-toe & peep-toe support + closed-shoe auto-pause:** 3D nails stay active barefoot and in verified open-toe/peep-toe shoes, and **automatically pause** only on closed shoes (zero clipping, with a clear status note in both the drawer and `Kiffeurs.exe`).
- **3 new signature looks (`16` total):** *Diva French*, *Nuit Royale*, and *Perle Boudoir*.

### What's New in v1.1.0 — Dedicated "Feet" Tab & 4 HD `.dgtex` Texture Packs
- **New 8th tab `Feet` (`Pieds`)** in both the in-game `O` drawer (**8 tabs** total, up from 7) and the `Kiffeurs.exe` companion app (with **5 smooth 3D preview cards**).
- **4 live-verified HD `.dgtex` foot texture packs** targeting Lucia's 4 verified foot keys (`684784BDAAF9DD3C` albedo, `5091E86DE6196BC3` normal, `9BAF566E90F2368A` `1024×1024` material/AO/roughness, `B7A892D94937FDF0` BC5 detail normal) + 1-click return to **Vanilla** (`stock`): **Clean Studio** (`clean`), **Ultra Detail** (`deep`), **Sandy Beach** (`sand`), and **Dirty Soles** (`dirty`).
- **Instant live skin toggles** *(work on ALL runners, Native & Classic)*: **Barefoot** (on/off with shoes), **Clean**, **Satin Sheen** (`0.45`), **Wet Feet** (`0.90`), plus **All as before** full restore.
- **Wet-skin fix:** removed `_SET_PED_VISUAL_WETNESS_RANGE(-2, 2)` after live testing because it greyed out Lucia's skin.

### What You Get in One Click
- **20 Toe Polishes** — From *Bare Morning*, *Warm Sand*, and *Crumpled Sheets* to *Worship Red*, *Fetish Gold*, *Crushed Raspberry*, *Forbidden Fuchsia*, and *Latex Black* (each with its own bilingual flavour line).
- **29 Original 3D Foot Jewels Sculpted in Blender** — Real `.zdr`/`.ztyp` 3D meshes pinned straight to Lucia's toe (`Toe10`, `Toe20`) and `Calf` bones that stay locked in place while she walks:
  - **23 Custom Toe Rings** across the 1st, 2nd & 3rd toes (*Solitaire*, *Beating Heart*, *Crown*, *Serpent*, *Three Rubies*, *Spiral*, *Eternity*, *Blossom*, *Moon*, *The Cage*, *Prayer Beads*, *Little Bells*, *Laurel*, *Rope*, *Chevron*…) + **8 multi-toe arrangements** (up to 6 rings at once).
  - **6 Custom 3D Ankle Chains & Cuffs** (*Fine Gold Chain*, *Red Heart Chain*, *String of Pearls*, *7-Charm Anklet*, *22-Bell Payal*, *Studded Black Ankle Cuff*) + **6 unlocked in-game anklets** (12 anklets total).
- **34 Matching Manicures** — *Red Stiletto*, *Feline Roses*, *Tiger French*, *Black Chrome*, *Lace*, *Gothic Letters*, *Pearl Croc*, *French Kiss*, and more — inspectable up close with dedicated Right Hand & Left Hand cameras.
- **16 Curated Signature Looks + Up to 8 Custom Looks** — One click dresses toes, 3D nails, ankles, rings, and hands together (*Foot Cult*, *Lady of the House*, *The Barefoot Bride*, *Vice Beach*, *Candy Shop*, *Fuchsia Neon*, *Wildcat*, *Ice Queen*, *The Captive*, *Boudoir*, *Jingle*, *Diva French*, *Nuit Royale*, *Perle Boudoir*…), plus **Surprise Me**, **Favourites** (`F`), and **Keep This Look**.
- **Smart Barefoot & Closed-Shoe Auto-Pause Logic** — Toe rings need bare feet (selecting one automatically slips Lucia's shoes off), while 3D long toenails work barefoot and in verified open-toe/peep-toe shoes and auto-pause only on closed shoes, and ankle chains leave her shoes untouched. Hit **All as before** anytime to restore her exact original outfit.
- **Boudoir Camera, Smart Zoom & Soft Lamp** — 8 dedicated inspection angles (6 floor-level foot angles + 2 hand angles), optical `×1 / ×1.5 / ×2` zoom that reframes onto a single foot so all five toes stay sharp, a warm ground-level **Soft Lamp** for night/shadow close-ups, and a **Tap her foot** animation.
- **Second-Screen Desktop Companion App (`Kiffeurs.exe`) + ShutterSix 4K DLSS 5 Bridge** — Built with Rust & Tauri 2. Every one of the 125 entries displays its **real in-game photograph** (browsable even while the game is closed), instant EN/FR toggle, Always-on-Top, and 1-click 4K capture:
  - **With [ShutterSix](https://github.com/t12lve/ShutterSix) installed:** fires full-quality 3840×2160 captures with optional **DLSS 5 Neural Rendering** over ShutterSix's local pipe.
  - **Without ShutterSix:** captures a clean full-resolution photo straight to `Pictures\Kiffeurs` (no ReShade required).
- **100% Save-Safe & Story-Safe** — Zero raw memory patching and **zero writes to your GTA VI `.sav` files**. Preferences live separately (`scripts\.data\kiffeurs.json`) and reapply automatically (`~0.8s`) after loads, outfit swaps, or hospital respawns. Uninstall anytime and your saves load 100% vanilla. Never replaces Lucia's story ankle monitor; waits politely in vehicles or while playing as Jason.

### Controls (Bilingual EN / FR)
- **`O`** *(or Controller `LB + D-pad Down`)* — Open / Close Kiffeurs Drawer *(rebindable in Settings to `NUM1`, `NUM3`, or `SUBTRACT`)*
- **`Arrows` / `D-pad`** — Navigate · **`Enter` / `A`** — Apply · **`Q` & `E` / `LB` & `RB`** — Switch Tab (`9` tabs)
- **`Space` / `X`** — Cycle Boudoir Camera Angle · **`F` / `Y`** — Favourite · **`Backspace` / `B`** — Close
*(The Windows installer sets both the mod and app to your chosen language automatically. You can also switch anytime in-game via `Réglages > Langue`, or top-right in the app.)*

### Requirements & Honest Limitations (`v1.1.0`)
- **Tested on:** GTA VI PC `1.0.2.1`, **Tequila Classic + [VISE](https://github.com/letilav0/VISE) `1.2.0`** (HD `.dgtex` packs verified live) and Tequila Native (live modes). ReShade is **not** required.
- **No 3D foot-shape mesh editor / morph sliders:** v1.1.0 enhances skin surface, normal, roughness, and cuticle detail via `.dgtex` textures and game natives rather than reshaping Lucia's rigged 3D foot geometry.
- **Runner requirement for `.dgtex` HD packs:** `vise-textures.asi` (VISE `1.2.0+` recommended) requires a DirectStorage or file-reading runner (**Tequila Classic**, **LMB**, **Darner**, **Anachronic**). **Tequila Native** currently stubs `XCRDAPI.dll!DStorageGetFactory`, so only the instant live `Feet` tab modes work on Tequila Native until Native exposes DirectStorage.
- **Minor GTA VI native quirks:** **Wet Feet** also adds a light wet sheen on shoulders (inherent to `_SET_PED_WETNESS_AMOUNT`), and **Dirty Soles** concentrates grime under soles and heels (3D ground contact, subtle from above while standing).
- **Offline single-player only.** Free & open-source (`GPL-3.0-or-later`), zero network calls, zero telemetry.

**Links:** [Official Launch Film (YouTube)](https://youtu.be/mwYJzYPtdhc) · [Interactive 3D Website](https://t12lve.github.io/Kiffeurs/) · [GitHub Repo & SHA-256 Checksums](https://github.com/t12lve/Kiffeurs/releases/latest) · [ShutterSix](https://github.com/t12lve/ShutterSix) · [VISE (MIT)](https://github.com/letilav0/VISE)
```

---

## 3. FULL MOD DESCRIPTION — FRANÇAIS (Markdown · Liens cliquables, 0 URL nue)
*Recommandé pour `gta6-mods.fr` (éditeur riche). Pour `gta6modding.net` (XenForo), utiliser la version BBCode en section 4.*

```markdown
Vernis d'orteils, 29 bagues d'orteil & chaînes de cheville 3D sculptées dans Blender, 34 manucures assorties, pieds nus et caméra Boudoir au ras du sol pour Lucia dans GTA VI — pilotables depuis un tiroir en jeu (`O`) ou une application compagnon sur votre deuxième écran.

▶ **[Regarder le film officiel de lancement sur YouTube (0:56)](https://youtu.be/mwYJzYPtdhc)** · **[Tourner les 29 bijoux en 3D sur le site](https://t12lve.github.io/Kiffeurs/)** · **[Code source & Releases GitHub](https://github.com/t12lve/Kiffeurs)**

### Pourquoi Kiffeurs ? *(Entre gens de goût, on se sait)* 😉
On ne va pas se mentir : quelqu'un allait finir par le faire. Plutôt que des menus bancals qui plantent sur `« No known kit »`, des pièces qui sautent au premier changement de tenue ou des bidouilles qui polluent les sauvegardes, on a préféré offrir aux kiffeurs de la vraie ingénierie. **Zéro jugement, zéro télémétrie, 100 % artisanat.**

### Nouveautés v1.2.0 — Onglet « Ongles 3D » (12 styles) & Reflets Miroir `.dgtex`
- **Nouvel 9e onglet `Ongles 3D`** dans le tiroir `O` en jeu (**9 onglets** au lieu de 8) et dans l'app compagnon `Kiffeurs.exe` (**7 onglets**, avec renommage d'*Orteils* en **Vernis**).
- **12 ensembles d'ongles longs 3D** sculptés sur mesure (profils **Carrés** & **Arrondis**, attachés individuellement aux 10 orteils) avec reflets vernis miroir uniformes : *French Blanc*, *French Ciel*, *French Royal*, *Fleur & Perles*, *Bordeaux Brillant*, *Corail Fleur*, *Noir Brillant*, *Nu Naturel*, *Rubis Brillant*, *French Arrondi*, *Rose Doux*, *Blanc Nacré*.
- **Reflets miroir RT/SSR `.dgtex` sur les ongles d'origine :** des textures `.dgtex` dédiées (`mod/kiffeurs/textures/ongles/`) offrent un brillant gel salon miroir à toutes les manucures et pédicures d'origine sur les lanceurs DirectStorage/Classic.
- **Chaussures ouvertes & pause auto sur chaussures fermées :** les ongles 3D restent actifs pieds nus et avec les chaussures ouvertes/peep-toe vérifiées, et se mettent **automatiquement en pause** uniquement sur chaussures fermées (zéro clipping).
- **3 nouveaux looks signatures (`16` au total) :** *Diva French*, *Nuit Royale* et *Perle Boudoir*.

### Nouveautés v1.1.0 — Onglet « Pieds » & 4 packs HD `.dgtex`
- **Nouvel 8e onglet `Pieds`** dans le tiroir `O` en jeu (**8 onglets** au lieu de 7) et dans l'application compagnon `Kiffeurs.exe` (**5 cartes d'aperçu 3D fluides**).
- **4 packs de textures HD `.dgtex` vérifiés en jeu** sur les 4 clés de pieds de Lucia (`684784BDAAF9DD3C` albédo, `5091E86DE6196BC3` normale, `9BAF566E90F2368A` matériau/AO/rugosité `1024×1024`, `B7A892D94937FDF0` normale de détail BC5) + retour en 1 clic vers **Jeu d'origine** (`stock`) : **Studio Propre** (`clean`), **Ultra Détail** (`deep`), **Plage Sablée** (`sand`) et **Pieds Sales** (`dirty`).
- **Bascules peau instantanées** *(fonctionnent sur TOUS les lanceurs, Native & Classic)* : **Pieds nus** (on/off avec chaussures), **Pieds propres**, **Peau satinée** (`0.45`), **Pieds humides** (`0.90`) et **Tout comme avant**.
- **Correctif peau humide :** `_SET_PED_VISUAL_WETNESS_RANGE(-2, 2)` a été retiré après tests en jeu car il grisait la peau de Lucia.

### Tout ce que vous débloquez en un clic
- **20 Vernis d'orteils** — De *Nu au réveil*, *Sable Chaud* et *Blanc Draps Froissés* jusqu'à *Rouge Adoration*, *Or Fétiche*, *Framboise Écrasée*, *Fuchsia Interdit* et *Noir Latex* (chacun avec son petit mot complice).
- **29 Bijoux 3D originaux sculptés dans Blender** — De vrais modèles `.zdr`/`.ztyp` attachés aux phalanges (`Toe10`, `Toe20`) et à la cheville (`Calf`) de Lucia, qui tiennent parfaitement pendant la marche :
  - **23 Bagues d'orteil sur mesure** pour le gros, le 2e et le 3e orteil (*Solitaire*, *Cœur Battant*, *Couronne*, *Serpent*, *Trois Rubis*, *Spirale*, *Éternité*, *Fleur*, *Lune*, *La Cage*, *Chapelet*, *Grelots*, *Laurier*, *Corde*, *Chevron*…) + **8 compositions multi-orteils** (jusqu'à 6 anneaux en même temps).
  - **6 Chaînes & Manchettes 3D inédites** (*Chaîne Fine en or*, *Chaîne au Cœur rouge*, *Rang de Perles*, *Breloques*, *Payal à 22 grelots*, *Manchette noire cloutée*) + **6 chevillères cachées du jeu** (12 bijoux de cheville au total).
- **34 Manucures assorties** — *Stiletto Rouge*, *Félin et Roses*, *French Tigre*, *Chrome Noir*, *Dentelle*, *Lettres Gothiques*, *Croco Nacré*, *French Baiser*… inspectables de près via les angles dédiés Main droite et Main gauche.
- **16 Looks signatures + jusqu'à 8 looks personnels** — Habillent orteils, ongles 3D, cheville, bagues et mains d'un seul geste (*Culte du Pied*, *Maîtresse de Maison*, *La Mariée Pieds Nus*, *Vice Beach*, *Boutique de Bonbons*, *Néon Fuchsia*, *Fauve*, *Reine des Glaces*, *La Captive*, *Boudoir*, *Clochettes*, *Diva French*, *Nuit Royale*, *Perle Boudoir*…), avec **Surprenez-moi**, **Coups de cœur** (`F`) et **Garder ce look**.
- **Logique pieds nus & pause auto** — Une bague d'orteil demande des pieds nus (la choisir retire automatiquement les chaussures), les ongles 3D fonctionnent pieds nus et avec les chaussures ouvertes/peep-toe vérifiées (et se mettent en pause uniquement sur chaussures fermées), tandis qu'une chaîne de cheville laisse ses chaussures en place. **Tout comme avant** rend instantanément à Lucia sa tenue exacte d'origine.
- **Caméra Boudoir, Zoom Optique & Lampe Douce** — 8 angles dédiés (6 vues de pieds au ras du sol + 2 vues de mains), zoom `×1 / ×1,5 / ×2` qui recadre automatiquement sur un pied pour ne jamais perdre les orteils, **Lampe douce** rasante pour la nuit et animation **Taper du pied**.
- **App Compagnon Bureau (`Kiffeurs.exe`) + Pont Photo ShutterSix 4K DLSS 5** — Application Rust / Tauri 2 synchronisée en direct : chacune des 125 pièces affiche sa **véritable photo prise en jeu** (consultable même jeu fermé), bascule FR/EN instantanée, mode Toujours devant et photo 4K en un clic :
  - **Avec [ShutterSix](https://github.com/t12lve/ShutterSix) installé :** photo 3840×2160 pleine qualité avec **DLSS 5 Neural Rendering** au choix via le tube local de ShutterSix.
  - **Sans ShutterSix :** capture nette pleine définition directement dans `Images\Kiffeurs` (aucun ReShade requis).
- **100 % Sûr pour vos sauvegardes** — Zéro patch mémoire, **zéro modification de vos fichiers de sauvegarde `.sav`** (vos parties se rechargent 100 % d'origine même après désinstallation). Remise automatique en `~0,8 s` après un chargement, un changement de tenue ou l'hôpital. Ne remplace jamais le bracelet électronique de l'histoire et patiente sagement en voiture ou avec Jason.

### Commandes (FR / EN)
- **`O`** *(ou Manette `LB + Flèche Bas`)* — Ouvrir / Fermer le tiroir *(modifiable dans Réglages : `NUM1`, `NUM3` ou `SUBTRACT`)*
- **`Flèches` / `Croix`** — Naviguer · **`Entrée` / `A`** — Choisir · **`Q` et `E` / `LB` et `RB`** — Changer d'onglet (`9` onglets)
- **`Espace` / `X`** — Changer d'angle Boudoir · **`F` / `Y`** — Coup de cœur · **`Retour arrière` / `B`** — Fermer

### Prérequis & Limites assumées (`v1.1.0`)
- **Testé sur :** GTA VI PC `1.0.2.1`, **Tequila Classic + [VISE](https://github.com/letilav0/VISE) `1.2.0`** (packs HD `.dgtex` vérifiés en jeu) et Tequila Native (modes instantanés). ReShade n'est **pas** nécessaire.
- **Pas d'éditeur de forme 3D ni de curseurs morph :** la v1.1.0 affine la surface de peau, les normales, la rugosité et les cuticules via `.dgtex` et natives du jeu, sans remodeler le maillage 3D rigged des pieds de Lucia.
- **Prérequis lanceur pour les packs HD `.dgtex` :** `vise-textures.asi` (VISE `1.2.0+` recommandé) exige un lanceur DirectStorage ou lecture de fichiers (**Tequila Classic**, **LMB**, **Darner**, **Anachronic**). **Tequila Native** stubbe actuellement `XCRDAPI.dll!DStorageGetFactory` : seuls les modes live de l'onglet `Pieds` y fonctionnent tant que DirectStorage n'est pas exposé.
- **Particularités natives de GTA VI :** **Pieds humides** ajoute aussi une légère brillance humide sur les épaules (inhérent à `_SET_PED_WETNESS_AMOUNT`), et **Pieds Sales** concentre la crasse sous la plante et les talons (contact au sol 3D, discret vu de dessus debout).
- **Solo hors-ligne uniquement.** Gratuit & open-source (`GPL-3.0-or-later`), zéro réseau, zéro télémétrie.

**Liens :** [Film officiel de lancement (YouTube)](https://youtu.be/mwYJzYPtdhc) · [Site vitrine 3D interactif](https://t12lve.github.io/Kiffeurs/) · [GitHub & Empreintes SHA-256](https://github.com/t12lve/Kiffeurs/releases/latest) · [ShutterSix](https://github.com/t12lve/ShutterSix) · [VISE (MIT)](https://github.com/letilav0/VISE)
```

---

## 4. VERSION BBCODE (`gta6modding.net` / Forums XenForo — 0 URL nue)

```bbcode
[B]Vernis d'orteils, 29 bagues d'orteil & chaînes de cheville 3D sculptées dans Blender, 34 manucures assorties, pieds nus et caméra Boudoir au ras du sol pour Lucia dans GTA VI[/B] — pilotables depuis un tiroir en jeu ([B]O[/B]) ou une application compagnon sur votre deuxième écran.

▶ [URL='https://youtu.be/mwYJzYPtdhc'][B]Regarder le film officiel de lancement sur YouTube (0:56)[/B][/URL] · [URL='https://t12lve.github.io/Kiffeurs/'][B]Tourner les 29 bijoux en 3D sur le site[/B][/URL] · [URL='https://github.com/t12lve/Kiffeurs/releases/latest'][B]Releases GitHub & SHA-256[/B][/URL]

[B]POURQUOI KIFFEURS ? (Entre gens de goût, on se sait ;)[/B]
Quelqu'un allait finir par faire un vrai mod pédicure et bijoux de pied pour Lucia. Plutôt que des menus qui plantent sur « No known kit » ou des bidouilles qui touchent aux sauvegardes, on a appliqué la même rigueur que [URL='https://github.com/t12lve/ShutterSix']ShutterSix[/URL]. Zéro jugement, zéro télémétrie, 100 % artisanat.

[B]NOUVEAUTÉS v1.2.0 (ONGLET ONGLES 3D, REFLETS MIROIR & PAUSE AUTO) :[/B]
[LIST]
[*][B]Nouvel 9e onglet Ongles 3D[/B] dans le tiroir O (9 onglets) et dans Kiffeurs.exe (7 onglets, Vernis renommé).
[*][B]12 ensembles d'ongles longs 3D[/B] (Carrés & Arrondis, French, Perles, Fleurs, Cristaux, Gel brillant) avec reflets vernis miroir.
[*][B]Reflets miroir RT/SSR (.dgtex)[/B] sur tous les ongles de mains et d'orteils d'origine (via vise-textures.asi sur lanceurs DirectStorage/Classic).
[*][B]Chaussures ouvertes & pause auto sur chaussures fermées :[/B] les ongles 3D restent actifs pieds nus et avec les chaussures ouvertes/peep-toe vérifiées, et se mettent en pause uniquement sur chaussures fermées (zéro clipping).
[*][B]3 nouveaux looks signatures[/B] (16 au total : Diva French, Nuit Royale, Perle Boudoir).
[/LIST]

[B]NOUVEAUTÉS v1.1.0 (ONGLET PIEDS & 4 PACKS HD .DGTEX) :[/B]
[LIST]
[*][B]Nouvel 8e onglet Pieds[/B] dans le tiroir O (8 onglets au total) et dans l'app compagnon Kiffeurs.exe (5 cartes d'aperçu 3D fluides).
[*][B]4 packs HD .dgtex[/B] sur les 4 clés vérifiées de Lucia (684784BDAAF9DD3C, 5091E86DE6196BC3, 9BAF566E90F2368A, B7A892D94937FDF0) + retour Jeu d'origine : Studio Propre (clean), Ultra Détail (deep), Plage Sablée (sand) et Pieds Sales (dirty).
[*][B]Modes instantanés (tous lanceurs Native & Classic) :[/B] Pieds nus (on/off), Pieds propres, Peau satinée (0.45), Pieds humides (0.90) et Tout comme avant. Correctif : _SET_PED_VISUAL_WETNESS_RANGE(-2, 2) retiré (grisait la peau).
[/LIST]

[B]TOUT CE QUE VOUS DÉBLOQUEZ EN UN CLIC :[/B]
[LIST]
[*][B]20 Vernis d'orteils[/B] — Nu au réveil, Rouge Adoration, Or Fétiche, Blanc Draps Froissés, Framboise Écrasée, Fuchsia Interdit, Noir Latex…
[*][B]29 Bijoux 3D originaux sculptés dans Blender[/B] — 23 bagues d'orteil (.zdr/.ztyp) attachées aux phalanges (Solitaire, Cœur Battant, Couronne, Serpent, Trois Rubis, Spirale, Éternité, Lune, La Cage, Chapelet, Grelots, Laurier…) + 8 compositions multi-orteils, et 6 chaînes & manchettes 3D inédites (Chaîne Fine, Chaîne au Cœur, Rang de Perles, Breloques, Payal à 22 grelots, Manchette cloutée) + 6 chevillères du jeu.
[*][B]34 Manucures assorties[/B] — Stiletto Rouge, Félin et Roses, French Tigre, Chrome Noir, Dentelle, Lettres Gothiques, Croco Nacré, French Baiser…
[*][B]16 Looks signatures + 8 emplacements persos[/B] — Culte du Pied, Maîtresse de Maison, La Mariée Pieds Nus, Vice Beach, Boudoir, La Captive, Clochettes, Diva French, Nuit Royale, Perle Boudoir…, bouton Surprenez-moi et Coups de cœur (F).
[*][B]Logique pieds nus, pause auto & Caméra Boudoir[/B] — Une bague retire automatiquement les chaussures, les ongles 3D fonctionnent pieds nus et avec les chaussures ouvertes/peep-toe vérifiées (pause auto uniquement sur chaussures fermées), une chevillère les laisse ; « Tout comme avant » rend la tenue d'origine exacte. 8 angles (6 pieds au ras du sol + 2 mains), zoom ×1 / ×1,5 / ×2, Lampe douce et animation Taper du pied.
[*][B]App Compagnon (Kiffeurs.exe, Rust + Tauri 2) + Pont 4K DLSS 5[/B] — Vraies photos en jeu pour les 125 pièces, bilingue FR/EN, et photo 4K via [URL='https://github.com/t12lve/ShutterSix']ShutterSix[/URL] (ou capture autonome sans ShutterSix ni ReShade).
[*][B]100 % Sûr pour vos sauvegardes[/B] — Zéro écriture dans les .sav, ne remplace jamais le bracelet électronique de l'histoire, attend en voiture ou avec Jason.
[/LIST]

[B]LIMITES ASSUMÉES & TRANSPARENCE (v1.1.0) :[/B]
[LIST]
[*]Pas d'éditeur de forme 3D ni de curseurs morph (surface de peau, normales, rugosité et cuticules via .dgtex et natives du jeu).
[*]Les packs HD .dgtex exigent vise-textures.asi (VISE 1.2.0+ recommandé) sur un lanceur DirectStorage / lecture fichier (Tequila Classic, LMB, Darner, Anachronic) ; sur Tequila Native (DStorageGetFactory stubbé), seuls les modes instantanés fonctionnent.
[*]Pieds humides ajoute une légère brillance sur les épaules (inhérent à _SET_PED_WETNESS_AMOUNT) ; Pieds Sales concentre la crasse sous la plante et les talons.
[/LIST]

[B]INSTALLATION (2 OPTIONS) :[/B]
[LIST=1]
[*][B]Installeur Windows guidé (Recommandé) :[/B] Fermez GTA VI, décompressez [ICODE]Kiffeurs-v1.2.0-Installer.zip[/ICODE] et lancez [ICODE]Kiffeurs-Setup-v1.2.0.exe[/ICODE]. Il détecte votre lanceur Tequila + [URL='https://github.com/letilav0/VISE']VISE[/URL], installe le mod, l'app et ouvre le guide illustré hors-ligne.
[*][B]Archive portable :[/B] Décompressez [ICODE]Kiffeurs.zip[/ICODE] et double-cliquez sur [ICODE]Installer.cmd[/ICODE] ([ICODE]Retirer.cmd[/ICODE] pour désinstaller).
[/LIST]

[B]Solo hors-ligne uniquement[/B] · Open-source (GPL-3.0-or-later) · Nécessite GTA VI 1.0.2.1 et [URL='https://github.com/letilav0/VISE']VISE 1.2.0+[/URL] (recommandé pour les packs .dgtex).
```

---

## 5. INSTALLATION INSTRUCTIONS (EN + FR — ShutterSix 2-Option Format)

### English
```text
TWO EASY WAYS TO INSTALL (GTA VI 1.0.2.1 + VISE 1.2.0+ recommended for .dgtex packs — No ReShade required):

Option A — Guided Windows Installer (Recommended):
1. Close GTA VI.
2. Extract Kiffeurs-v1.2.0-Installer.zip and run Kiffeurs-Setup-v1.2.0.exe (also available directly on GitHub Releases).
3. The wizard auto-detects your Tequila/VISE folder, installs the mod, the Kiffeurs.exe companion app, and opens the illustrated offline HTML guide (EN / FR).
   (Note: the installer is unsigned, so Windows SmartScreen may show a prompt — verify via SHA256SUMS.txt on GitHub.)
4. Start GTA VI using your launcher's PLAY button so the 29 custom .zdr/.ztyp 3D jewels and .dgtex foot packs load on startup.
   (.dgtex HD packs require a DirectStorage/file-reading runner like Tequila Classic, LMB, Darner, or Anachronic; live Feet modes work on Tequila Native too.)
5. On foot as Lucia, press O (or LB + D-pad Down on controller) — or open Kiffeurs from your Start Menu for second-screen control and 4K photos.

Option B — Portable ZIP (No Installer):
1. Close GTA VI, extract Kiffeurs.zip anywhere, and double-click Installer.cmd.
2. Launch GTA VI via the launcher's PLAY button, and run Kiffeurs.exe directly from the extracted folder.

To uninstall: close GTA VI and remove Kiffeurs from Windows Installed Apps (or run Uninstall.cmd for the portable ZIP). Your save files remain 100% vanilla.
```

### Français
```text
DEUX FAÇONS SIMPLES D'INSTALLER (GTA VI 1.0.2.1 + VISE 1.2.0+ recommandé pour les packs .dgtex — ReShade non requis) :

Option A — Installeur Windows guidé (Recommandé) :
1. Fermez GTA VI.
2. Décompressez Kiffeurs-v1.2.0-Installer.zip et lancez Kiffeurs-Setup-v1.2.0.exe (aussi dispo directement sur les Releases GitHub).
3. L'assistant détecte automatiquement votre dossier Tequila/VISE, installe le mod, l'application Kiffeurs.exe et ouvre le guide illustré hors-ligne (FR / EN).
   (L'installeur n'est pas signé : Windows peut afficher un avertissement SmartScreen — vérifiez l'empreinte dans SHA256SUMS.txt sur GitHub.)
4. Lancez GTA VI par le bouton JOUER de votre lanceur (les 29 bijoux 3D .zdr/.ztyp et les textures .dgtex se chargent au démarrage du jeu).
   (Les packs HD .dgtex exigent un lanceur DirectStorage / lecture fichier comme Tequila Classic, LMB, Darner ou Anachronic ; les modes live fonctionnent aussi sur Tequila Native.)
5. En jeu avec Lucia à pied, appuyez sur O (ou LB + Flèche Bas à la manette) — ou ouvrez Kiffeurs depuis le menu Démarrer pour piloter sur un second écran et shooter en 4K.

Option B — Archive portable (Sans installeur) :
1. Fermez GTA VI, décompressez Kiffeurs.zip et double-cliquez sur Installer.cmd.
2. Lancez le jeu par le bouton JOUER, puis ouvrez Kiffeurs.exe directement depuis le dossier.

Pour désinstaller : fermez GTA VI et retirez Kiffeurs dans Paramètres > Applications installées de Windows (ou double-cliquez sur Retirer.cmd pour le zip portable). Vos sauvegardes restent 100 % intactes.
```

---

## 6. RELEASE FILES & SHA-256 CHECKSUMS (`dist/` — `v1.2.0`)

Verified from `dist\SHA256SUMS.txt`:

| File | Size | SHA-256 | Best Used For |
| :--- | :---: | :--- | :--- |
| `dist\Kiffeurs-v1.2.0-Installer.zip` | `14.73 MiB` (`15,448,929` bytes) | `48c67b92d102938d373ceff4e90535d85ccb2a34b8da1c508a5c74e664d8f4bc` | **All mod hosters** (`gta6-mods.fr`, `gta6mods.site`, `gta6modding.net`, `LibertyCity.net`, `ViceMods`) — wraps `Kiffeurs-Setup-v1.2.0.exe` + readmes in a hoster-accepted `.zip` |
| `dist\Kiffeurs-Setup-v1.2.0.exe` | `15.21 MiB` (`15,945,890` bytes) | `b4cbfe056e130732a1de05fcfb21a282555d80d96890f58a52f1c1c36b5335f9` | **GitHub Releases** direct download (`v1.2.0`) |
| `dist\Kiffeurs.zip` | `42.00 MiB` (`44,043,929` bytes) | `181914ff06706a23dfb048058176675a2df4db7092a0c10cf4d182dfe6fdafde` | **GitHub Releases** portable no-installer ZIP (`v1.2.0`) + alternative upload |

---

## 7. GALLERY ORDER (`01`–`10`) & AI DISCLOSURE CHECKBOXES

All images are pre-sized and strictly under **`1 MB`** (hoster limit: `2 MB`):

### Option B — Canonical 10-Shot Promo Series (`promo/hook/01..10.jpg`) — **Recommended**
Matches ShutterSix's exact `10/10` canonical hoster gallery (`1600×900`, `189 KB – 615 KB` each):
1. `01_for_those_who_know.jpg` — Cover / Hero (*Boudoir*, *Kiffeur = French for Enjoyer*)
2. `02_custom_3d_jewels.jpg` — Macro 3 Blender toe rings in-game
3. `03_one_click_looks.jpg` — Triptych *Boudoir / The Captive / Jingle Payal*
4. `04_say_it_you_looked.jpg` — *The Captive* (*Studded Cuff*, *The Cage*) & save safety
5. `05_bells_and_gold.jpg` — *Ice Queen / 22-Bell Payal* & smart barefoot logic
6. `06_in_game_drawer.jpg` — In-game `O` drawer (8 tabs in v1.1.0, 8 Boudoir angles)
7. `07_second_screen_app.jpg` — Desktop app `Kiffeurs.exe` (real in-game photos + 4K DLSS 5)
8. `08_match_the_hands.jpg` — 34 matching manicures (hand close-up + 3×3 grid)
9. `09_29_jewels_sheet.jpg` — Full studio contact sheet of all 29 Blender 3D models
10. `10_guided_installer.jpg` — Guided Windows Installer (`Kiffeurs-Setup-v1.1.0.exe`)

### Additional v1.1.0 Verified Before / After Boards (`promo/before_after/*.jpg`, all raw in-game captures `< 530 KB`)
- `01_avant_apres_detail_packs.jpg` (`1908×1264`, `521 KB`) — Vanilla vs Clean Studio (HD) vs Ultra Detail (HD)
- `02_avant_apres_sand_dirty.jpg` (`1908×956`, `366 KB`) — Vanilla vs Sandy Beach (`sand`) vs Dirty Soles (`dirty`)
- `03_modes_live_et_tiroir.jpg` (`1920×1011`, `474 KB`) — Live O modes, 8-tab drawer Feet tab, dry vs wet body sheen comparison

- *Use of AI for the images:* **`[x] Partially`** (slides `01`–`05` use real GTA VI captures of Lucia & Blender jewels enhanced with Nano Banana 35mm direct-flash lighting; UI drawer, desktop app, 34-manicure grid, 29-model Blender sheet, and Windows installer are raw captures).
- *Square `1:1` avatar/grid variant:* `promo/miniatures_flash/flash_01_boudoir_1x1.jpg` or `flash_02_captive_1x1.jpg`.

### Option A — 100% Pure In-Game Gallery (`AI images: No`)
Recommended if you want to tick **`[x] No`** on `Use of AI for the images` (e.g. strict non-AI preference on `gta6-mods.fr`):
- Cover: `promo/miniatures/thumb_01_hero_16x9.jpg` (`561 KB`) or `thumb_02_showcase_16x9.jpg` (`795 KB`)
- Gallery: `promo/screenshots/01_barefoot_bride_signature.jpg`, `02_drawer_rings_ingame.jpg`, `05_custom_toe_rings_crimson.jpg`, `06_custom_toe_rings_gold.jpg`, `07_custom_ankle_chains.jpg`, `08_manicure_closeup.jpg`, `09_29_blender_jewels_sheet.jpg`, `10_companion_app_desktop.jpg` (or `_fr.jpg`), `15_guided_installer_en.jpg` (or `_fr.jpg`).
- *Use of AI for the images:* **`[x] No`** (0 AI pixels — 100% real GTA VI captures, Blender Cycles renders & live UI screenshots).

### Mod Creation AI Checkbox (All Hosters)
- *Use of AI for the creation of this mod:* **`[x] Partially`** (human direction, testing, Blender/RAGE pipeline & ShutterSix companion heritage + AI-assisted development).
- *Declaration checkbox:* **`[x] Checked`** (GitHub repo `https://github.com/t12lve/Kiffeurs` is already `PUBLIC`; Release `v1.1.0` published by `@verifier`).
