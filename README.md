# Kiffeurs

Vernis, bagues d'orteil, chaînes de cheville, mains et pieds nus pour Lucia, dans GTA VI. Solo hors ligne.
Un tiroir dans le jeu (F11), et une app compagnon à côté. Français et anglais.

![Le tiroir](docs/tiroir.jpg)
![L'app](docs/app.png)

## Installer
`dist\Kiffeurs\Installer.cmd`, jeu fermé. `Retirer.cmd` enlève tout. Mode d'emploi : `paquet\LISEZMOI.txt`.
Le jeu se lance toujours par le bouton JOUER du lanceur (shaders déjà préparés).

## Où trouver quoi
| Dossier | Contenu |
|---|---|
| `mod\kiffeurs\` | Le mod VISE (Luau) et ses tests |
| `companion\` | L'app : `app\` (Rust, Tauri 2), `ui\` (page), `tests\` |
| `donnees\catalogue.json` | Source unique des 20 vernis, 6 bijoux, 8 bagues, 34 manucures et 10 looks |
| `outils\` | Catalogue, images, bijoux Blender, tests, paquet |
| `paquet\` | Installeur et mode d'emploi |
| `essai\` | Lancement et essais sur la copie du profil. `essai\data\` contient une copie de sauvegarde : ne pas publier |
| `marque\` | Logo |
| `JOURNAL.md`, `PLAN.md` | Constats, puis ce qui reste |

## Construire
```powershell
python outils\catalogue.py
```
```powershell
sh outils/tester.sh
```
```powershell
cargo build --release --manifest-path companion\Cargo.toml
```
```powershell
node companion\tests\ui.smoke.mjs
```
```powershell
python outils\empaqueter.py
```

## Comment ça marche
- App vers jeu : `%LOCALAPPDATA%\VISE\custom_menu_cmd.json`, une demande à la fois. L'app la renvoie jusqu'à recevoir son numéro (`ack`).
- Jeu vers app : clé `state` de `scripts\.data\kiffeurs.json`, toutes les 4 s et à chaque changement.
- Photos : tube nommé de ShutterSix s'il est là (DLSS 5 au choix), sinon image de la fenêtre.
- Kiffeurs n'écrit pas dans les sauvegardes : il garde le choix à part et le remet.

## Règles du projet
- Lucia seulement. Les PNJ viendront plus tard.
- Essais sur la copie du profil. Ne jamais écraser une sauvegarde, ni en copier une d'un lanceur à l'autre. `garde.ps1` avant et après chaque lancement.
- Ne pas empiéter sur ShutterSix : verrou `D:\_gta6_verrou`, 30 min au plus.
- Ne jamais remplacer le bracelet électronique (71FA0D78, 843B3916).
- ExtendedShops (PolyForm Strict) et Leonida Outfitters (tous droits réservés) : ne pas copier leur code.
- Lire un modèle ou une texture dans les fichiers du jeu : seulement avec l'accord de l'utilisateur.
- Ne pas lancer Blender s'il est déjà utilisé.

## Licences
App : GPL-3.0-or-later (reprend du code de ShutterSix Companion, même auteur). Police Archivo : OFL. VISE : MIT.
