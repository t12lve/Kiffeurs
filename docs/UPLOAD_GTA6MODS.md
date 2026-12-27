# KiFFEURS v1.0.0 — Mod Host Upload Kit (EN + FR, Copy-Paste Field by Field)

Calibrated for **gta6-mods.fr**, **gta6mods.site**, **ViceMods**, **LibertyCity.net**, **gta6modding.net**, **gtaviki.com**, and **gta6repo.com** — matching the exact release workflow of **ShutterSix**.

---

## 1. MOD TITLES (Pick According to Character Limit)

- **Full International Title (EN — Recommended for `gta6mods.site`, `ViceMods`, `LibertyCity`, `gtaviki`, `gta6repo`):**
  `Kiffeurs — Lucia Pedicure, 29 Custom Toe Rings & Anklets, Manicures & Companion App`
- **Cheeky Connoisseur Variant (EN):**
  `Kiffeurs — Luxury Pedicure, 29 Custom Foot Jewels, Barefoot Boudoir Cam & Desktop App`
- **Titre Français (Recommandé pour `gta6-mods.fr` & `gta6modding.net`):**
  `Kiffeurs — Pédicure, 29 Bagues d'Orteil & Chaînes 3D, Manucures & App Compagnon pour Lucia`

### `.gta6mods/mod.yml` Template (once your `mod:` ID is assigned on `gta6mods.site`)
```yaml
mod: <YOUR_MOD_ID>
name: "Kiffeurs — Lucia Pedicure, 29 Custom Toe Rings & Anklets, Manicures & Companion App"
category: Player
```

---

## 2. CATEGORY & TAGS

- **Category:** `Player` / `Character` / `Clothing & Accessories` *(or `Scripts` if accessories aren't listed)*
- **Tags:** `Lucia`, `Pedicure`, `Jewelry`, `Toe Rings`, `Anklets`, `Manicure`, `Barefoot`, `Companion App`, `VISE`, `ShutterSix`
- **Requires VISE?** **YES** (`VISE v1.0.1+` on `Tequila v0.7.1+`, offline single-player). *ShutterSix is optional (unlocks 4K DLSS 5 capture from the companion app).*

---

## 3. FULL MOD DESCRIPTION — ENGLISH VERSION (Copy-Paste)

```text
Polish, custom 3D toe rings, ankle chains, manicures, bare feet, and a floor-level boudoir camera for Lucia in GTA VI — driven from an in-game drawer (F11) or a second-screen desktop companion app.

WAIT — WHAT DOES "KIFFEUR" MEAN?
In French slang, "kiffer" means to genuinely savor and appreciate something without apology. A "kiffeur" is literally an "Enjoyer" — a connoisseur of the finer details. If you know, you know. ;)

Someone was going to build this mod eventually. We just decided fellow enjoyers deserved proper engineering instead of broken outfit swaps, disappearing pieces, or corrupted story saves. Zero judgment. Zero telemetry. Pure craftsmanship.

WHAT YOU GET IN ONE CLICK:
• 20 Toe Polishes — From Bare Morning, Warm Sand, and Crumpled Sheets to Worship Red, Fetish Gold, Crushed Raspberry, Forbidden Fuchsia, and Latex Black.
• 29 Original 3D Foot Jewels Sculpted in Blender — Not recycled textures: actual 3D models pinned to Lucia's toe and calf bones that stay put while she walks:
  - 23 Custom Toe Rings across the 1st, 2nd & 3rd toes (Solitaire, Beating Heart, Crown, Serpent, Three Rubies, Spiral, Eternity, Blossom, Moon, The Cage, Prayer Beads, Little Bells, Laurel, Rope, Chevron…) + 8 multi-toe ring arrangements (up to 6 rings at once).
  - 6 Custom 3D Ankle Chains & Cuffs (Fine Gold Chain, Red Heart Chain, String of Pearls, 7-Charm Anklet, 22-Bell Payal, Studded Black Ankle Cuff) + 6 unlocked in-game anklets.
• 34 Matching Manicures — Red Stiletto, Feline Roses, Tiger French, Black Chrome, Lace, Gothic Letters, Pearl Croc, French Kiss, and more.
• 13 Curated Signature Looks + Custom Presets — One click dresses toes, ankles, rings, and hands together (Foot Cult, Lady of the House, The Barefoot Bride, Vice Beach, Candy Shop, Fuchsia Neon, Wildcat, Ice Queen, The Captive, Boudoir, Jingle…), plus "Surprise Me", Favourites (F), and "Save This Look".
• Smart Barefoot Logic — Toe rings need bare feet (selecting one automatically slips Lucia's shoes off so nothing clips or floats in heels), while ankle chains leave her shoes untouched. Hit "All as before" anytime to restore her exact original outfit.
• Boudoir Camera, Optical Zoom & Soft Lamp — 8 dedicated inspection angles (6 floor-level foot angles + 2 hand angles), smart x1 / x1.5 / x2 zoom that keeps all five toes framed, a warm Soft Lamp key light for night/shadow close-ups, and a "Foot Tap" animation.
• Second-Screen Desktop App (Kiffeurs.exe) + ShutterSix DLSS 5 Bridge — Built with Rust & Tauri 2. Pick looks on your second monitor with live SVG previews and snap 4K screenshots:
  - With ShutterSix installed: fires full-quality 4K captures with optional DLSS 5 Neural Rendering over ShutterSix's local pipe.
  - Without ShutterSix: captures a clean lossless photo straight to Pictures\Kiffeurs.
• 100% Save-Safe & Story-Safe — Zero raw memory patching and ZERO writes to your GTA VI save files. Your look is stored separately and re-applied automatically (~0.8s) after loads, outfit swaps, or hospital respawns. Never overwrites Lucia's story ankle monitor. Waits politely in cars or while playing as Jason.

CONTROLS (BILINGUAL EN / FR):
• F11 (or Controller LB + D-pad Down) : Open / Close Kiffeurs Drawer (rebindable in Settings)
• Arrows / D-pad : Navigate | Enter / A : Apply | Q & E / LB & RB : Switch Tab
• Space / X : Cycle Boudoir Camera Angle | F / Y : Favourite | Backspace / B : Close
(Switch to English in-game via Réglages > Langue, or top-right "English" button in the app.)

OFFLINE SINGLE-PLAYER ONLY. Open-source (GPL-3.0-or-later), zero network calls, zero telemetry.
Built for VISE v1.0.1+ (MIT, by letilav0) on Tequila v0.7.1+. Pairs seamlessly with ShutterSix.
```

---

## 4. FULL MOD DESCRIPTION — VERSION FRANÇAISE (Copier-Coller)

```text
Vernis d'orteils, bagues d'orteil 3D sur mesure, chaînes de cheville, manucures, pieds nus et caméra boudoir au ras du sol pour Lucia dans GTA VI — pilotables depuis un tiroir en jeu (F11) ou une application compagnon sur votre deuxième écran.

POURQUOI KIFFEURS ? (ENTRE GENS DE GOÛT, ON SE SAIT ;)
On ne va pas se mentir : quelqu'un allait finir par le faire. Plutôt que des menus bancals qui plantent sur « No known kit », des pièces qui sautent au premier changement de tenue ou des bidouilles qui polluent les sauvegardes, on a préféré offrir aux kiffeurs de la vraie ingénierie. Zéro jugement, zéro télémétrie, 100 % artisanat.

TOUT CE QUE VOUS DÉBLOQUEZ EN UN CLIC :
• 20 Vernis d'orteils — De Nu au réveil, Sable Chaud et Blanc Draps Froissés jusqu'à Rouge Adoration, Or Fétiche, Framboise Écrasée, Fuchsia Interdit et Noir Latex (chacun avec son petit mot complice).
• 29 Bijoux 3D originaux sculptés dans Blender — De vrais modèles 3D attachés aux phalanges et à la cheville de Lucia, qui tiennent parfaitement pendant la marche :
  - 23 Bagues d'orteil sur mesure pour le gros, le 2e et le 3e orteil (Solitaire, Cœur Battant, Couronne, Serpent, Trois Rubis, Spirale, Éternité, Fleur, Lune, La Cage, Chapelet, Grelots, Laurier, Corde, Chevron…) + 8 compositions multi-orteils (jusqu'à 6 anneaux en même temps).
  - 6 Chaînes & Manchettes 3D inédites (Chaîne Fine en or, Chaîne au Cœur rouge, Rang de Perles, Breloques, Payal à 22 grelots, Manchette noire cloutée) + 6 chevillères cachées du jeu.
• 34 Manucures assorties — Stiletto Rouge, Félin et Roses, French Tigre, Chrome Noir, Dentelle, Lettres Gothiques, Croco Nacré, French Baiser…
• 13 Looks signatures + vos propres créations — Habillent orteils, chevilles, bagues et mains d'un seul clic (Culte du Pied, Maîtresse de Maison, La Mariée Pieds Nus, Vice Beach, Boutique de Bonbons, Néon Fuchsia, Fauve, Reine des Glaces, La Captive, Boudoir, Clochettes…), avec bouton « Surprenez-moi », Coups de cœur (F) et « Garder ce look ».
• Logique pieds nus maline — Une bague d'orteil demande des pieds nus (la choisir retire les chaussures pour éviter tout flottement dans des talons), tandis qu'une chaîne de cheville laisse ses chaussures en place. « Tout comme avant » rend instantanément à Lucia sa tenue exacte d'origine.
• Caméra Boudoir, Zoom Optique & Lampe Douce — 8 angles dédiés (6 vues de pieds au ras du sol + 2 vues de mains), zoom x1 / x1,5 / x2 qui recadre automatiquement sur un pied pour ne jamais perdre les orteils, Lampe douce rasante pour la nuit et animation « Taper du pied ».
• App Compagnon Bureau (Kiffeurs.exe) + Pont ShutterSix DLSS 5 — Application Rust / Tauri 2 synchronisée en direct, aperçu illustré temps réel et déclencheur photo 4K :
  - Avec ShutterSix installé : photo 4K pleine qualité avec DLSS 5 Neural Rendering au choix via le tube local de ShutterSix.
  - Sans ShutterSix : capture nette de la fenêtre directement dans Images\Kiffeurs.
• 100 % Sûr pour vos sauvegardes — Zéro écriture mémoire brute, ZÉRO modification de vos fichiers de sauvegarde GTA VI (vos parties se rechargent normalement même après désinstallation). Remise automatique en ~0,8 s après un chargement, un changement de tenue ou l'hôpital. Ne remplace jamais le bracelet électronique de l'histoire et patiente sagement en voiture ou avec Jason.

COMMANDES (FR / EN) :
• F11 (ou Manette LB + Flèche Bas) : Ouvrir / Fermer le tiroir (modifiable dans Réglages)
• Flèches / Croix : Naviguer | Entrée / A : Choisir | Q et E / LB et RB : Changer d'onglet
• Espace / X : Changer d'angle Boudoir | F / Y : Coup de cœur | Retour / B : Fermer

SOLO HORS-LIGNE UNIQUEMENT. Open-source (GPL-3.0-or-later), zéro réseau, zéro télémétrie.
Nécessite VISE v1.0.1+ (MIT, par letilav0) sous Tequila v0.7.1+. S'associe idéalement avec ShutterSix.
```

---

## 5. INSTALLATION INSTRUCTIONS (EN + FR)

### English
```text
1. Close GTA VI. Make sure VISE (v1.0.1 or newer) is installed in your Tequila launcher (v0.7.1 Native recommended).
2. Extract Kiffeurs.zip anywhere and double-click Installer.cmd.
3. Always launch GTA VI via the launcher's PLAY button (note: the 29 custom 3D jewels load on game startup).
4. In-game as Lucia, press F11 (or LB + D-pad Down on controller) to open the drawer — or run Kiffeurs.exe on your desktop for second-screen control and 4K photos.
   (To switch the drawer to English: Réglages > Langue > English.)

To uninstall: close GTA VI and double-click Uninstall.cmd. Your save files remain 100% untouched.
```

### Français
```text
1. Fermez GTA VI. Vérifiez que VISE (v1.0.1 ou plus récent) est bien installé dans votre lanceur Tequila (v0.7.1 moteur natif recommandé).
2. Décompressez Kiffeurs.zip et double-cliquez sur Installer.cmd.
3. Lancez le jeu avec le bouton JOUER du lanceur (les 29 bijoux 3D sont chargés au démarrage du jeu).
4. En jeu avec Lucia, appuyez sur F11 (ou LB + Flèche Bas à la manette) pour ouvrir le tiroir — ou lancez Kiffeurs.exe depuis le bureau pour piloter sur un second écran et prendre vos photos 4K.

Pour désinstaller : fermez le jeu et double-cliquez sur Retirer.cmd. Vos sauvegardes restent 100 % intactes.
```

---

## 6. GALLERY & AI DISCLOSURE CHECKBOXES (`gta6-mods.fr` / `gta6mods.site` / `ViceMods`)

All files in [`promo/miniatures_flash/`](../promo/miniatures_flash/), [`promo/miniatures/`](../promo/miniatures/), [`promo/screenshots/`](../promo/screenshots/), and [`promo/thumbnails/`](../promo/thumbnails/) are pre-sized and strictly under **`2 MB`** (`134 KB – 806 KB`):

- **Option A — 100% Pure In-Game Gallery (Zero AI pixels — recommended on hosts that penalize AI images, e.g. `gta6-mods.fr`):**
  Cover: `promo/miniatures/thumb_01_hero_16x9.jpg` or `thumb_02_showcase_16x9.jpg` (100% real captures + real Blender Cycles renders) + gallery `promo/screenshots/01_barefoot_bride_signature.jpg` through `10_companion_app_desktop.jpg` (`--style signature`).
  - *Use of AI for the images:* **`[x] No`** (100% real GTA VI captures, Blender renders & live UI screenshots).
- **Option B — Harsh Flash Edition Cover & Gallery (Highest visual punch for GitHub, Reddit, Discord, YouTube, X, `gta6mods.site`, `ViceMods`, `LibertyCity`):**
  Cover `16:9`: `promo/miniatures_flash/flash_01_boudoir_16x9.jpg` or `flash_02_triptych_16x9.jpg` (`1:1` avatar/grid: `flash_01_boudoir_1x1.jpg` / `flash_02_captive_1x1.jpg`) + watermarked Harsh Flash shots `promo/screenshots/11_harsh_flash_boudoir_both.jpg` through `14_harsh_flash_reine_both.jpg` + `02_drawer_rings_ingame.jpg`, `09_29_blender_jewels_sheet.jpg`, `10_companion_app_desktop.jpg`.
  - *Use of AI for the images:* **`[x] Partially`** (real GTA VI captures of Lucia & Blender models enhanced with Nano Banana direct-flash lighting + corner emblem; UI and Blender renders are raw).
- *Use of AI for the creation of this mod:* **`[x] Partially`** (human direction, testing, Blender/RAGE pipeline & ShutterSix companion heritage + AI-assisted development).
