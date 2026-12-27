# Visuels Promo & Watermark Automatique — KiFFEURS

Ce dossier rassemble les miniatures d'accroche (**Nano Banana**) et la galerie de captures réelles watermarkées prêtes à poster sur GitHub, Reddit, Discord, X et les hébergeurs de mods (`< 2 Mo`, `<= 1600 px`).

## 0. Série Canonique des 10 Promo Shots (`promo/hook/` & `promo/clean/`) — Style ShutterSix

Générée par [`../outils/promo_shots.py`](../outils/promo_shots.py) en `1600×900` (`189 Ko – 653 Ko`, `< 1 Mo`) :
- `promo/hook/` : avec titre d'accroche **Bebas Neue** bicolore + watermark discret bas-gauche — **prêt à glisser sur les 7 mod hosts (`gta6-mods.fr`, `gta6mods.site`, `ViceMods`, `LibertyCity`, `gta6modding`, `gtaviki`, `gta6repo`), GitHub et réseaux.**
- `promo/clean/` : mêmes visuels sans le gros titre + watermark discret — pour galeries sobres et site web.
- `promo/planche.jpg` : planche récapitulative `5×2` des 10 promo shots.

| # | Fichier | Accroche (`hook/`) | Fonction illustrée |
| :---: | :--- | :--- | :--- |
| `01` | `01_for_those_who_know.jpg` | `FOR THOSE WHO KNOW.` | Identité *Kiffeur = Enjoyer*, look *Boudoir* HD Harsh Flash |
| `02` | `02_custom_3d_jewels.jpg` | `29 CUSTOM 3D JEWELS.` | Gros plan `bij_5` Harsh Flash (3 bagues Blender portées ensemble) |
| `03` | `03_one_click_looks.jpg` | `ONE CLICK. 13 LOOKS.` | Triptyque oblique *Boudoir* / *The Captive* / *Jingle Payal* |
| `04` | `04_say_it_you_looked.jpg` | `SAY IT. YOU LOOKED.` | *The Captive* (*Manchette cloutée*, *La Cage*, *Noir Latex*) & sûreté sauvegardes |
| `05` | `05_bells_and_gold.jpg` | `TWENTY-TWO BELLS. NO SECRETS.` | Split *Ice Queen* / *Jingle Payal*, logique pieds nus & bracelet judiciaire respecté |
| `06` | `06_in_game_drawer.jpg` | `PRESS F11. DON'T BLINK.` | Tiroir en jeu `F11` (7 onglets, 8 angles Boudoir, zoom ×2, lampe douce) |
| `07` | `07_second_screen_app.jpg` | `SECOND SCREEN.` | App bureau Tauri (`app-en.jpg`, vraies photos en jeu) + pont photo ShutterSix 4K DLSS 5 |
| `08` | `08_match_the_hands.jpg` | `MATCH THE HANDS. OBVIOUSLY.` | Main au flash + mosaïque 3×3 des 34 manucures réelles (`p4.jpg`) |
| `09` | `09_29_jewels_sheet.jpg` | `ALL 29 MODELS.` | Planche studio intégrale des 29 modèles Blender `.zdr`/`.ztyp` (sans superposition) |
| `10` | `10_guided_installer.jpg` | `ONE-CLICK SETUP.` | Installeur Windows guidé (`Kiffeurs-Setup-v1.0.0.exe`), détection auto VISE & guide hors-ligne |

---

## 1. Miniatures Pro `16:9` & `1:1`

### A. Pack « Harsh Flash / Flash trop près » (`promo/miniatures_flash/`) — **Recommandé**
Basé sur les nouvelles captures de Claude (`tiroir_en.jpg`, `look_captive.jpg`, `look_clochettes.jpg`, `o.jpg`) sublimées par **Nano Banana** en flash direct 35mm (`promo/harsh_flash/`) + rendus 3D Blender (`outils/miniatures_flash.py`) :
- Planche comparative : `promo/miniatures_flash/_planche_flash.jpg`
- `16:9` (`1920×1080`) : `flash_01_boudoir_16x9.jpg`, `flash_02_triptych_16x9.jpg`, `flash_03_reine_16x9.jpg`
- `1:1` (`1200×1200`) : `flash_01_boudoir_1x1.jpg`, `flash_02_captive_1x1.jpg`, `flash_03_clochettes_1x1.jpg`

### B. Pack 100 % In-Game Brut sans IA (`promo/miniatures/`)
Basé exclusivement sur les captures brutes et rendus Cycles Blender (`outils/miniatures.py`) — coche **`AI images: No`** sur les hébergeurs stricts :
- Planche comparative : `promo/miniatures/_planche_miniatures.jpg`
- `16:9` : `thumb_01_hero_16x9.jpg`, `thumb_02_showcase_16x9.jpg`, `thumb_03_boudoir_16x9.jpg`
- `1:1` : `thumb_01_hero_1x1.jpg`, `thumb_02_showcase_1x1.jpg`, `thumb_03_boudoir_1x1.jpg`

### C. Miniatures illustrées & Affiche `4:5` (`promo/thumbnails/`)

Générées avec **Nano Banana** autour de la direction artistique Vice City / bijouterie boudoir et du mot-symbole officiel `KiFFEURS` (avec l'ongle verni rouge sur le `i`) :

| Fichier | Format | Langue / Accroche | Usage |
| :--- | :---: | :--- | :--- |
| `01_hero_en_16x9.jpg` | `16:9` | `POLISH · TOE RINGS · ANKLE CHAINS — FOR THOSE WHO KNOW` | Bannière `README.en.md`, Reddit, Discord EN, YouTube, X |
| `01_hero_fr_16x9.jpg` | `16:9` | `VERNIS · BAGUES D'ORTEIL · CHAÎNES DE CHEVILLE — ON SE SAIT.` | Bannière `README.md`, Discord FR, forums FR |
| `02_boudoir_4x5.jpg` | `4:5` (`864×1080`) | `29 CUSTOM JEWELS · 20 POLISHES · ZERO JUDGMENT` | Post vertical réseaux sociaux / affiche vitrine |

Le sceau d'angle haute définition (`KIFFEURS · CONNOISSEUR EDITION`) est conservé dans [`../marque/badge_nano.png`](../marque/badge_nano.png) et détouré automatiquement en RGBA par `outils/watermark.py`.

---

## 2. Galerie de Captures Réelles Watermarkées (`promo/screenshots/`)

Toutes tirées de vraies sessions GTA VI (`1.0.2.1` + Tequila `0.7.1` + VISE `1.0.1`), des rendus Blender (`outils/bijoux.py`) et de l'application compagnon Tauri :

| Fichier | Ce qu'il montre | Style de watermark |
| :--- | :--- | :--- |
| `01_barefoot_bride_both.jpg` | Look *La Mariée Pieds Nus* au ras du sol (vernis blanc, alliance, chaîne cœurs) | `both` (Signature + Sceau) |
| `01_barefoot_bride_signature.jpg` | Même capture, watermark 100 % logo officiel (sans sceau Nano Banana) | `signature` |
| `01_barefoot_bride_seal.jpg` | Même capture, sceau doré *Connoisseur Edition* seul | `seal` |
| `02_drawer_rings_ingame.jpg` | Lucia devant sa muscle car + tiroir `F11` ouvert sur les bagues 3D | `signature` |
| `03_drawer_anklets_ingame.jpg` | Lucia + tiroir `F11` ouvert sur les chaînes de cheville 3D | `signature` |
| `04_lucia_muscle_car_barefoot.jpg` | Plan pied entier Lucia pieds nus & chaîne d'or appuyée contre sa voiture | `both` |
| `05_custom_toe_rings_crimson.jpg` | Planche macro en jeu de 10 bagues Blender sur vernis *Rouge Adoration* | `both` |
| `06_custom_toe_rings_gold.jpg` | Planche macro en jeu des bagues dorées Blender (*Couronne*, *Serpent*, *Corde*…) | `both` |
| `07_custom_ankle_chains.jpg` | Planche macro en jeu des chaînes de cheville (*Breloques*, *Chaîne Fine*, *Perles*) | `both` |
| `08_manicure_closeup.jpg` | Gros plan en jeu sur la manucure et les bracelets de Lucia | `both` |
| `09_29_blender_jewels_sheet.jpg` | Planche studio haute définition des 29 bijoux originaux Blender (watermark en case vide bas-droite) | `signature` |
| `10_companion_app_desktop.jpg` / `_fr.jpg` | L'application de bureau `Kiffeurs.exe` (vraies photos en jeu + barre photo DLSS 5, EN & FR) | natif |
| `15_guided_installer_en.jpg` / `_fr.jpg` | L'installeur Windows guidé `Kiffeurs-Setup-v1.0.0.exe` (détection auto Tequila/VISE, EN & FR) | natif |
| `11_harsh_flash_boudoir_both.jpg` / `_sig.jpg` | *Boudoir* au flash direct 35mm (*Rouge Adoration*, *Chaîne au Cœur* & *Cœur Battant*) | `both` / `signature` |
| `12_harsh_flash_captive_both.jpg` | *La Captive* au flash direct 35mm (*Noir Latex*, *Manchette cloutée* & *La Cage*) | `both` |
| `13_harsh_flash_clochettes_both.jpg` | *Clochettes* au flash direct 35mm (*Or Fétiche*, *Payal 22 grelots* & *Grelots*) | `both` |
| `14_harsh_flash_reine_both.jpg` | *Reine des Glaces* au flash direct 35mm (vernis blanc, trio de bagues & chaîne or) | `both` |

> **Astuce hébergeurs (`gta6-mods.fr`, etc.) :** si un site pénalise la case *« Images générées par IA »*, uploadez uniquement des captures passées avec `--style signature` (aucun pixel IA, 100 % jeu + logo officiel) et cochez **`No`**.

---

## 3. Watermarker automatiquement vos futurs screenshots (`outils/watermark.py`)

### Une seule image
```powershell
# Style complet (signature KiFFEURS à gauche + sceau Connoisseur Edition à droite)
python outils\watermark.py capture.png promo\screenshots\ma_photo.jpg --style both --tagline "FOR THOSE WHO KNOW"

# Style sobre 100 % non-IA (comme ShutterSix)
python outils\watermark.py capture.png promo\screenshots\ma_photo.jpg --style signature
```

### Tout un dossier d'un coup (batch)
```powershell
python outils\watermark.py "$env:USERPROFILE\Pictures\Kiffeurs" promo\screenshots --style both --tagline "ON SE SAIT"
```

### Mode automatique en direct pendant que vous jouez (`--watch`)
Lancez cette commande dans un terminal avant votre session photo : chaque capture prise depuis `Kiffeurs.exe` ou `ShutterSix` est immédiatement redimensionnée (`1600 px`), compressée proprement sous `1,95 Mo` et watermarkée dans `promo\screenshots\` :
```powershell
python outils\watermark.py "$env:USERPROFILE\Pictures\Kiffeurs" promo\screenshots --style both --tagline "FOR THOSE WHO KNOW" --watch
```
