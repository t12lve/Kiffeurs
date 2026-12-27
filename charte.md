# Charte graphique & éditoriale — KiFFEURS

Document de référence unique pour l’identité visuelle, les couleurs exactes, la typographie, le ton et les règles d’usage de **KiFFEURS** (mod en jeu, application compagnon, miniatures, captures watermarkées et film de lancement).

---

## 1. Positionnement & Ton éditorial

- **Nom :** `KiFFEURS` (en typographie courante : **Kiffeurs** ; en logo : le point du `i` est un ongle verni rouge carmin).
- **Traduction culturelle (EN) :** *« Kiffeur »* vient de l’argot français *kiffer* (savourer, apprécier sans complexe) — à expliquer aux anglophones comme l’équivalent exact de **« Enjoyer » / « Connoisseur »**.
- **Ton :** complice (*« on se sait / if you know, you know »*), joueur, sensuel, assumé, **zéro kinkshame**, **jamais explicite ni vulgaire**.
- **Posture esthétique :** *haute joaillerie & boudoir sombre × crépuscule Vice City* — jamais de menus trainer néon criards. On traite un vernis et une bague d’orteil avec la même rigueur d’ingénierie et de mise en scène qu’un boîtier photo ou une pièce d’horlogerie.
- **Accroches officielles :**
  - **EN :** `FOR THOSE WHO KNOW.` · `NO JUDGMENT. JUST CRAFTSMANSHIP.` · `ZERO SAVE POLLUTION.`
  - **FR :** `ON SE SAIT.` · `ENTRE GENS DE GOÛT.` · `ZÉRO JUGEMENT. 100 % ARTISANAT.`

---

## 2. Identité & Assets officiels (`marque/`)

| Asset | Chemin | Rôle & règle d’usage |
| :--- | :--- | :--- |
| **Logo complet** | `marque/logo.png` | Pied verni rouge à chevillère cœur or + mot-symbole `KiFFEURS`. Usage : en-têtes larges, app compagnon. |
| **Emblème pied** | `marque/pied.png` | Icône verticale du pied verni + chevillère cœur. Usage : watermarks, favicons, badges. |
| **Mot-symbole** | `marque/mot.png` | `KiFFEURS` blanc pur avec l’ongle rouge carmin sur le `i`. Toujours sur fond sombre ou avec ombre portée douce. |
| **Sceau luxe** | `marque/badge_nano.png` | Médaillon circulaire or & émail carmin `KIFFEURS · CONNOISSEUR EDITION` (fond noir `#000000` converti en RGBA par `outils/watermark.py`). |
| **Main vectorielle** | `marque/jeu/hand*.svg` | Générée par `marque/main.py` dans le style exact du pied du logo (`#C98D62` → `#DDAA80` → `#AD6C48`, contour `#A3633F`). |

### Règles sur les visuels & watermarks
- **Captures statiques à publier :** passées dans `outils/watermark.py` (`<= 1600 px`, `< 1,95 Mo`).
  - `--style signature` : logo officiel uniquement (100 % non-IA, recommandé pour les hébergeurs avec case *AI images = No*).
  - `--style seal` : sceau doré `CONNOISSEUR EDITION` seul.
  - `--style both` : signature en bas à gauche (+ micro-tagline optionnelle) + sceau en bas à droite.
- **Vidéos / films Motion Design :** **aucun watermark d’angle** dans le film (le branding vit dans les cartons et le lock final).

---

## 3. Palette UI Produit (Tiroir en jeu & App Compagnon)

Principe du produit (`companion/ui/style.css` & `mod/kiffeurs/scripts/lib/panel.luau`) : **aplats sombres sobres, un seul accent framboise/carmin, zéro effet parasite, contraste élevé (WCAG)**.

| Token CSS | Variable Luau (`panel.luau`) | Hex | RGB (`0–255`) | RGB normalisé (`0–1`) | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `--base` | `DRAWER` | `#16181B` | `22, 24, 27` | `0.086, 0.094, 0.106` | Fond principal (tiroir en jeu, fenêtre app) |
| `--area` | `SURFACE` | `#1E2126` | `30, 33, 38` | `0.118, 0.129, 0.149` | Cartes, tuiles au repos, panneaux secondaires |
| `--up` | — | `#282C33` | `40, 44, 51` | `0.157, 0.173, 0.200` | Survol (`:hover`), boutons d’action |
| `--on` | `ACTIVE` | `#31363E` | `49, 54, 62` | `0.192, 0.212, 0.243` | Tuile sélectionnée / focus actif |
| `--ink` | `INK` | `#E8EAEF` | `232, 234, 239` | `0.910, 0.918, 0.937` | Texte principal, bordure de focus |
| `--ink2` | `INK2` | `#A9AFBA` *(app)* / `#9CA3AF` *(jeu)* | `169, 175, 186` | `0.612, 0.639, 0.686` | Texte secondaire, légendes, onglets inactifs |
| `--ink3` | `INK3` | `#8B919D` *(app)* / `#747B88` *(jeu)* | `139, 145, 157` | `0.455, 0.482, 0.533` | Libellés discrets, états désactivés |
| `--love` | `ACCENT` | `#E0245E` | `224, 36, 94` | `0.878, 0.141, 0.369` | **Accent unique** : élément porté, onglet actif, cœur favori, état en cours |
| `#shoot` | — | `#CF1F55` *(hover `#B81A4A`)* | `207, 31, 85` | `0.812, 0.122, 0.333` | Bouton principal « Prendre la photo » |
| `#link.live` | — | `#57B97B` | `87, 185, 123` | `0.341, 0.725, 0.482` | Voyant de connexion active (« Lucia est prête ») |

### Géométrie UI
- Grille tiroir : largeur de référence `468 px` (pour `1080p`), marges `24 px`, espacement `--gap: 8px`, rayons discrets `4 px` (boutons/tuiles) à `6 px` (panneaux), cibles tactiles/clavier `>= 44 px`.
- Indicateur d’état actif : filet bas de `3 px` en `--love` (`#E0245E`).

---

## 4. Palette Promo, Miniatures & Motion Design

Utilisée pour `outils/miniatures.py`, `promo/`, les couvertures hébergeurs et le film de lancement (`docs/PROMPT_VIDEO_NEON_XHIGH.md`). Plus chaude et joaillière que l’UI outil :

| Rôle | Nom | Hex | RGB (`0–255`) | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Fond velours** | Obsidian Velvet | `#0C090E` | `12, 9, 14` | Fond sombre, dégradés d’accroche, vignettage cinéma |
| **Or principal** | 18k Jewelry Gold | `#ECBE5C` | `236, 190, 92` | Filets `2–4 px`, cadres de cartes/loupes, reflets |
| **Or titre** | Champagne Bright Gold | `#FCE094` | `252, 224, 148` | Titres chiffrés (`29 CUSTOM JEWELS`), contour fin des pilules |
| **Rouge laque** | Crimson Lacquer | `#CE182A` | `206, 24, 42` | Pilules d’accroche, lueurs radiales, écho à l’ongle du logo |
| **Rouge profond** | Crimson Velvet | `#8A0C1A` | `138, 12, 26` | Halo d’ambiance arrière-plan sur grilles sombres |
| **Fuchsia Vice** | Vice Dusk Rim | `#BF0F99` | `191, 15, 153` | Touche lumineuse secondaire (crépuscule Miami / Vice City) |
| **Ivoire chaud** | Warm Travertine Cream | `#F8F2EA` | `248, 242, 234` | Sous-titres, micro-légendes, définitions éditoriales |

### Métaux & matières du catalogue (`donnees/catalogue.json`)
- **Or bijoux :** `#D9A62E`
- **Argent / Chrome :** `#C9CCD3` (variante claire `#D7D9DE`)
- **Perle / Nacre :** `#EFE9DF`
- **Cuir & métal noir (Manchette / Cage / Clous) :** `#2A2A30` (profond `#17171A`)
- **Peau (illustrations SVG logo/main) :** `#DDAA80` (lumière) · `#C98D62` (ton moyen) · `#AD6C48` (ombre) · `#A3633F` (trait)

### Teintes signatures des vernis (`donnees/catalogue.json`)
- **Rouge Adoration** *(Worship Red)* : `#B3141E`
- **Or Fétiche** *(Fetish Gold)* : `#B8975A`
- **Noir Latex** *(Latex Black)* : `#141416`
- **Blanc Draps Froissés** *(Crumpled Sheets)* : `#EFECE6`
- **Rose Bonbon** *(Candy Pink)* : `#DE5CB6`
- **Fuchsia Interdit** *(Forbidden Fuchsia)* : `#BF0F99`
- **Orange Braise** *(Ember Orange)* : `#C9471C`
- **Nu au réveil** *(Bare Morning)* : `#D9A79A`

---

## 5. Typographie

| Police | Source | Licence | Usage |
| :--- | :--- | :--- | :--- |
| **Archivo** *(Variable `100–900`)* | `marque/fonts/Archivo.woff2` | SIL OFL 1.1 (`OFL-Archivo.txt`) | **Police officielle du projet** : interface app compagnon (`14px` corps, `700` titres, `600` onglets), sous-titres et pilules en `Black 900` / `Bold 700` sur les miniatures. |
| **Bebas Neue** | Utilisée en display promo | SIL OFL 1.1 | Titres d’impact très grand format en capitales serrées sur les miniatures (`29 CUSTOM JEWELS`, `FOR THOSE WHO KNOW`), harmonisée avec la famille ShutterSix. |
| **Serif éditorial italique** *(optionnel vidéo)* | Motion design uniquement | — | Réservé aux citations de dictionnaire (`kif·feur`) et aux répliques chuchotées dans le film de lancement. |

### Règles typographiques miniatures & promo
- Maximum **2 tailles dominantes** par visuel + 1 pilule ou micro-légende.
- Lisible en **0,3 s à 240 px de large** (toujours un dégradé sombre `#0C090E` ou une ombre portée gaussienne douce derrière les lettres).
- Tracking aéré sur les petites capitales (`+1,5` à `+3,5 px`) pour la touche « maison de joaillerie ».

---

## 6. Formats de livraison visuels

| Support | Dimensions | Poids cible | Dossier |
| :--- | :--- | :--- | :--- |
| **Miniature 16:9** *(YouTube, cover mod, GitHub, X)* | `1920×1080` (ou `1600×900`) | `< 1,8 Mo` | `promo/miniatures/` & `promo/thumbnails/` |
| **Miniature 1:1** *(Grilles mod-hosts, Discord, profils)* | `1200×1200` | `< 1,8 Mo` | `promo/miniatures/` |
| **Affiche verticale 4:5** *(Réseaux sociaux)* | `864×1080` / `1600×2000` | `< 1,8 Mo` | `promo/thumbnails/` |
| **Captures galerie watermarkées** | Largeur max `1600 px` | `< 1,95 Mo` | `promo/screenshots/` |
| **Film de lancement** | `1920×1080`, `60 fps` CFR | H.264 High, `-14 LUFS` | `launch-film/` |
