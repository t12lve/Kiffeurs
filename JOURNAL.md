# Kiffeurs : journal

But : mode pédicure pour GTA VI, sur Lucia seulement. Ordre : ligne de commande, fenêtre, puis salon de beauté. Bijoux de cheville en bêta.

## 2026-12-26, étape 0 : essai en jeu (11:46 à 11:59)

Jeu 1.0.2.1, Tequila 0.6.0, VISE 0.9.10. Essai sur une copie du profil (`essai\data`), jamais sur la vraie sauvegarde.

### Constaté
- Le catalogue des pièces chargées se lit en mémoire : image du jeu + `0xAB566C0`. Le type `C9469A2B` = `joaat("toenails")`, `C612EE21` = `joaat("anklets")`, `D7C6BADD` = `joaat("shoes")`.
- Variante de base à passer : `44E21C90`. Une pièce se pose par `"0x44E21C90<piece>"`.
- Un seul lieu et une seule session : lister les pièces présentes, ne pas écrire les 12 en dur (l'ancien catalogue n'en donne que 6 à Lucia).
- 12 pièces `toenails` présentes au début et à la fin de l'essai. Les 12 sont acceptées et visibles sur Lucia. Noms de couleur donnés à l'œil :

| Pièce | Couleur | Pièce | Couleur |
|---|---|---|---|
| 70DAE552 | rose naturel (origine) | 299E5342 | blanc |
| FE41A91E | rouge | 7364C788 | blanc 2 |
| 312DF4E4 | rouge brique | 87DC3486 | noir |
| 667F46A8 | vieux rose | 9978F936 | noir 2 |
| 3FB391E1 | doré | 3CAEDF7A | noir 3 |
| C5853363 | beige | AA97ECE9 | noir 4 |

- Chevillères : il faut d'abord charger une tenue du personnage (`VISE::_REQUEST_MODEL_OUTFIT`, 0,1 à 0,3 s), sinon la pièce est absente. Liste des tenues d'un modèle : table à `0x78A9640`, voir `outfits()` dans `sonde.luau`.
  - `ie_emmob_f_00` : C02A377B (cuir brun, cœur), 9ECA30EE (chaîne argent, cœur).
  - `cs_monalisa` : B1452070 (manchette strass), 02BB8067 (manchette noire).
  - 71FA0D78 et 843B3916 (2 variantes) : bracelet électronique supposé, non posé.
- Chaussures d'origine (31B30392) : mules transparentes ouvertes, les ongles roses se voient à travers. Les retirer n'était pas nécessaire. Vernis de couleur et chevillère avec ces mules : non essayés.
- Retour au look d'origine : liste des pièces identique, 41 sur 41. Visage, coiffure, maquillage et saleté non vérifiés (`_COPY_PED_OUTFIT_TO_COLLECTION` ne les compare pas ; voir `_COPY_APPEARANCE_OF_PED_TO_OUTFIT_COLLECTION`).
- VISE : pas de `coroutine` ni de `os.clock` ; `vise.wait` pour attendre ; 120000 pas par appel ; 16 lignes de journal par tick.

### Panne
Premier lancement arrêté, code 5 : la carte graphique n'a plus répondu pendant 30 s (`card wait`), à l'écran d'accueil, avant la sonde. Premières erreurs dans `sl.dlss_g` (génération d'images 4x). Second lancement avec `frame_generation = off` dans la copie : pas de panne. Un seul essai de chaque : cause probable, pas prouvée. Le second lancement est parti alors que le clavier était utilisé : le code de `calme.py` n'était pas testé, à corriger.

### Non testé
Visage et coiffure après le retour ; poser une chevillère puis changer de vernis (la pièce de cheville n'est plus chargée une fois la tenue source relâchée, la pose peut être refusée : garder ou recharger cette tenue) ; sauvegarder puis recharger ; changer de tenue ; sandales ; marche et cinématiques ; les 12 vernis ailleurs sur la carte ; Jason ; autres tenues à chevillère.

### Fichiers
`essai\sonde.luau` (sonde), `sonde.py` (pose et lit), `photo.py`, `planche.py`, `lancer.ps1`, `captures\planche_resultat.jpg`. Rien ne reste dans le dossier du jeu.

## 2026-12-26, midi : décisions, sans essai
- Persistance et suite du travail remises à cette nuit, à la demande de l'utilisateur. Liste dans `PLAN.md`, section « Cette nuit ».
- L'utilisateur demande dans la fenêtre : captures d'écran, zoom de près, activation du DLSS 5. ShutterSix a déjà les commandes (`frame_subject`, `capture_raw`, `set_dlss5`), lues dans `src\mcp\mcp_bridge.cpp`.

## 2026-12-26, après-midi : collecte références & modèles 3D libres
- Collecte et audit indépendant (SHA-256, magic bytes, CRC ZIP, licences, anti-doublons) de **76 fichiers primaires validés** (**147 002 653 octets / 140,19 MiB**, 0 corrompu, 0 doublon) : 25 images de référence (`modeles\references\bijoux_pied_v2\`), 21 `.stl` de bagues/anneaux (`modeles\telechargements\bagues\`) et 30 archives `.zip` de chaînes/maillons/chevillères/manchettes/breloques (`modeles\telechargements\chaines_chevillieres\`).
- Journal consolidé : [`docs/journal_telechargements_2026-12-26.md`](docs/journal_telechargements_2026-12-26.md).
