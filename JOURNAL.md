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

## 2026-12-27, nuit : le mod complet
Jeu 1.0.2.1, Tequila 0.7.1, VISE 1.0.1 (le jeu signale VISE 1.1.0), moteur natif. Tout sur la copie du profil. Vraie sauvegarde contrôlée avant et après chaque lancement : 52 fichiers, 0 différence.

### Fait
- Mod VISE : tiroir à 7 rubriques, 6 angles de pieds et 2 de mains, zoom x1, x1,5, x2, lampe douce, pieds nus, taper du pied, surprise, retour à l'origine.
- App compagnon Tauri, installeur, paquet.
- 29 bijoux originaux faits dans Blender (`outils/bijoux.py`, planche `docs/bijoux_blender.png`). Mis dans le jeu le matin : voir plus bas.

### Constaté
- Bagues : objet `prop_am_ped_ring_01a` attaché aux os Toe10 et Toe20. Avec des talons elles flottent : montrées pieds nus seulement. Elles tiennent pendant la marche.
- Remuer les orteils : impossible, le jeu repose la peau au sol. Remplacé par « Taper du pied » (os Foot).
- F5 à F10 sont pris par Tequila et VODKA : touche du tiroir F11.
- Zoom : viser le milieu des deux pieds perd les orteils. Au-dessus de x1, la caméra vise un pied.
- La première demande de l'app s'est perdue une fois au début d'une partie. Cause exacte non prouvée (lecture par VISE pendant l'écriture, probable). Corrigé par accusé de réception et renvoi.
- ShutterSix répond avant la fin de l'écriture si elle dure plus de 8 s : l'app attend `mcp_last_capture.json`.
- Un paquet ajouté pendant que le jeu tourne n'est pas pris : redémarrer. Un paquet déjà chargé se recharge à chaud.

### Essais en jeu
| Situation | Résultat |
|---|---|
| Fermer, relancer | vernis, bijou, bagues, mains, pieds nus reviennent seuls |
| Changer de tenue (simulé) | remis en 0,8 s |
| Mourir | le jeu rhabille à 11 s, Kiffeurs remet en 0,8 s |
| Jason, puis Lucia | Kiffeurs attend, puis remet tout |
| Voiture | attend, applique à la descente |
| Partie sans Kiffeurs | sauvegarde v1278 écrite par le jeu à 03:54:19 pendant que Lucia portait « La Mariée » ; rechargée sans le mod : vernis 70DAE552 et chaussures 31B30392 d'origine |
| App sans réglage d'essai | trouve le vrai lanceur, dit que le mod n'y est pas installé, garde la langue |
| Looks depuis l'app | 8 sur 8, 3 à 4 s ; premier clic à froid 2,3 s |
| Photo avec DLSS 5 | 3840 x 2160, 11 s |
| Photo sans ShutterSix | 3840 x 2160, testée par `cargo test -- --ignored` |

### Pannes
- 01:21 : écran bleu du PC, avec le jeu et un Chrome sans fenêtre ouverts. Cause inconnue.
- 02:08 : jeu fermé seul après un rechargement à chaud avec des pièces empruntées. Soupçon : tenues relâchées au déchargement. Elles ne le sont plus ; pas de nouvelle panne dans les 8 sessions suivantes.

### Non testé
Cinématique et mission ; sauvegarde manuelle puis rechargement dans la même session ; manette ; autres lieux avec les 34 manucures ; second moteur (`tequila.exe` à la racine) ; installation sur le vrai lanceur ; app en jeu plein écran exclusif.

## 2026-12-27, matin : les 29 bijoux dans le jeu, et les vraies photos dans l'app
Même jeu et même copie du profil. Accord de l'utilisateur pour lire deux fichiers du jeu, et ces deux-là seulement : `Prop_Am_Camera_Action_01a.#dr` et `am_electronics.#typ`.

### Fait
- `outils/bijoux_jeu.py` convertit les 29 bijoux en objets du jeu, avec l'appareil photo du jeu comme donneur de matière. Le résultat va dans `mod/kiffeurs/stream`, hors de Git : il contient des données tirées du jeu.
- Chaque bague est réglée sur les 1er, 2e et 3e orteils. Le 3e orteil a été recentré à la demande de l'utilisateur.
- App : plus aucun dessin. Chaque article montre sa photo prise dans le jeu (`companion/ui/photos`, faites par `essai/photos.py`).
- Documentation, installeur et retrait en français et en anglais.

### Constaté
- L'objet donneur a une seule géométrie opaque (matière 0). La matière 2 est du verre : l'or y paraît transparent. Donc une seule matière par bijou ; pour l'or, la palette de couleurs sert aussi de reflet.
- Les fichiers de `stream` sont lus au démarrage du jeu seulement. Les scripts se rechargent à chaud.
- `VISE::_CREATE_OBJECT` ne rend pas l'objet créé, et le jeu peut le créer longtemps après. Un bijou est resté au sol une fois. Corrigé : un objet arrivé trop tard est supprimé (test « a jewel that the game makes too late »).
- Les chaînes du jeu sont à la cheville droite. Les six nôtres sont à la gauche.
- Pour des photos identiques : heure et météo fixes (`essai/studio.py`), puis temps du jeu à 0 (`essai/figer.py`). Les ordres de tenue passent quand même.
- Cinq manucures unies (Prune, Citron, Pêche, Orange, Pomme) ne sont en mémoire que si le jeu les a chargées pour des passants. Leur liste change d'une partie à l'autre. Elles étaient alors refusées, et avec elles les looks « Vice Beach » et « Presque Sage ». Corrigé : le catalogue leur donne une tenue d'où les emprunter, trouvée par `essai/sources.py`. « Pomme », absente au moment de l'essai, est posée en 2,1 s.
- Les 29 autres manucures et les 12 premiers vernis étaient présents à chacune des mesures de `essai/presence.py`. Ils n'ont pas de source.

### Essais en jeu
| Situation | Résultat |
|---|---|
| Les 34 manucures et les 13 looks, à la suite, trois passages | premier : « Pomme » absente ; deuxième, avec sa source : tout est posé, mais « Presque Sage » est mal annoncé (voir plus bas) ; troisième, après correction et avec un test plus strict : 47 sur 47 |
| Partie sans Kiffeurs, avec nos bijoux | sauvegarde v1387 écrite par le jeu à 11:24:23 pendant que Lucia portait « Les Clochettes » (payal et grelots) ; rechargée sans le mod : vernis 70DAE552 et chaussures 31B30392 d'origine, ni bracelet ni manucure, aucune panne |
| « Tout comme avant » avec bague, chaîne et vernis | tout part, ses mules et son vernis reviennent, rien au sol |
| Fermer, relancer avec « Boudoir » | bague, chaîne, vernis et mains reviennent seuls |

### Défaut corrigé
- « Nu au réveil » est le vernis d'origine de Lucia (`70DAE552`). Le mod le laissait en place, ce qui est juste, mais il annonçait « comme avant » au lieu de « nu ». L'app marque la case d'après le choix : rien de faux dans l'app. Corrigé dans `closet.luau`, avec un test. `essai/mains.py` comptait ce délai de 40 s comme une réussite : il exige maintenant l'état exact.

### Panne
- 10:46 : le jeu s'est arrêté seul (assertion `0xc000001d`, `tequila.exe+0x20c5a02`). Juste avant : environ 500 tenues demandées en deux minutes par l'outil de recherche, coupé en route, puis le mod rechargé à chaud. Cause probable, pas prouvée. Pas de nouvelle panne dans la session suivante (20 minutes, deux passages complets, un rechargement à chaud).

## 2026-12-27, midi : installeur Windows et guide
Essai en jeu de 12:03 à 12:50 sur ma copie du lanceur. Vraie sauvegarde contrôlée avant et après : 52 fichiers, 0 différence.

### Fait
- `installeur/Kiffeurs.iss` : pose le mod dans chaque moteur qui a VISE, l'app et le guide dans `%LOCALAPPDATA%\Programs\Kiffeurs`. Français et anglais ; la langue choisie devient celle du mod et de l'app. Page de fin : ouvrir le guide et laisser un tip, les deux cochés.
- `guide/` : une page par langue, sans connexion. `outils/empaqueter.py` fait le zip, l'installeur et `SHA256SUMS.txt`.
- Pas de ReShade : ni le mod ni l'app ne s'en servent.
- 13 photos de looks refaites, pieds propres. Les 101 autres étaient déjà propres.

### Constaté
- Sans ReShade ni ShutterSix (seul `C:\WINDOWS\SYSTEM32\dxgi.dll` est chargé) : tiroir en anglais et en français, vernis, chaîne, bague, manucure, retour à l'origine et photo 4K de l'app fonctionnent. Photo de l'app : 4,3 s en version livrée, 36 s en version de développement.
- Saleté de Lucia : `PERSCHAR::_RESET_PERSCHAR_DIRT` (`u32->`, D058819F) l'enlève, comme la douche. `PED::CLEAR_PED_ENV_DIRT` ne suffit pas. Voir `essai/propre.py`.
- La même remise à zéro répétée toutes les 30 images, avec le temps figé, fait refuser des tenues (« not dressed (refused) », 12 lignes). Une seule fois : aucun refus.
- À-coups « perf hitch » : au moins 38 lignes, toutes attribuées à `vise-luau`, 473 ms au plus, processeur à 100 % (le jeu seul en prend 67 %). Tiroir ouvert, sans rien toucher : 1 en 50 s. Beaucoup tombent pendant la navigation dans le tiroir, mais aussi pendant une compilation. Tiroir fermé, ou navigation sans autre charge : pas mesuré. Cause non prouvée.
- Installeur lancé depuis une console et retiré depuis l'autre : la clé de désinstallation reste dans la copie privée du registre de la première. Le vrai registre est propre. Installer et retirer depuis la même console.
- VISE 1.1.0 (27 décembre) : son script de paquet écrit toujours `plugins/vise-luau.asi` et `"packages"`, que l'installeur cherche. Le mod n'a pas été essayé avec.

### Non testé
VISE 1.1.0 en jeu ; cinématiques, missions, manette ; sauvegarde manuelle puis rechargement ; cause de l'arrêt du jeu de 10:46 ; installation sur un autre PC. L'installeur n'est pas signé : Windows peut afficher un avertissement.
