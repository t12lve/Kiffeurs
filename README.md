# Kiffeurs

Mode pédicure pour GTA VI, sur Lucia. Le dossier s'appelle `D:\Kiffeur`, l'application « Kiffeurs ».

État au 2026-12-26 : étape 0 (essai en jeu) réussie. Aucun code d'application encore écrit. Suite : étape 1, la ligne de commande.

## Où trouver quoi
| Fichier | Contenu |
|---|---|
| `PLAN.md` | Étapes, idées ajoutées, points ouverts |
| `JOURNAL.md` | Ce qui a été fait et constaté, codes des pièces |
| `essai\` | Sonde, scripts et photos de l'étape 0 |
| `essai\data\` | Copie du profil Tequila pour les essais. Contient une copie de la sauvegarde : ne pas publier |
| `docs\conversation.md` | Messages et réponses de la conversation d'origine |
| `docs\vise\` | Documentation et extraits de source de VISE (licence MIT), copiés le 2026-12-26 |
| `catalogue\` | `peds.json` et `characters.json`, tirés du jeu 1.0.2.1 par une session plus ancienne. Ne pas publier |

## Règles du projet
- Lucia seulement. Les PNJ viendront plus tard.
- Solo hors ligne.
- Textes de l'application en français et en anglais.
- Essais sur la copie du profil. Ne jamais écraser une sauvegarde, ni en copier une d'un lanceur à l'autre.
- Si Lucia porte son bracelet électronique, ne pas toucher à l'emplacement `anklets`.
- Garder le look d'origine avant tout changement, et savoir le remettre.
- ExtendedShops (PolyForm Strict) et Leonida Outfitters (tous droits réservés) : ne pas copier leur code.
- Lire dans les fichiers du jeu une texture ou un modèle : seulement avec l'accord de l'utilisateur.
- Tenir `JOURNAL.md` à jour pour qu'une autre session puisse reprendre.

## Refaire un essai
```powershell
D:\Kiffeur\essai\lancer.ps1
```
Le jeu attend Espace à l'accueil. Une fois en partie avec Lucia :
```powershell
python D:\Kiffeur\essai\sonde.py lire
```
```powershell
python D:\Kiffeur\essai\sonde.py vite "toenails:0x44E21C90FE41A91E"
```
```powershell
python D:\Kiffeur\essai\sonde.py origine
```
À la fin, retirer `E:\vodkaGTA\tequila\scripts\kiffeurs_sonde.luau`. `photo.py` utilise l'outil de `D:\ShutterSix\tools\shuttersix-mcp`.
