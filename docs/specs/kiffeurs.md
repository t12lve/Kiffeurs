# Kiffeurs : spécification

Français | [English](kiffeurs.en.md)

## But

Changer le vernis des orteils, le bijou de cheville et le vernis des mains de Lucia, en jeu, sans rien casser.
Le ton est joueur et sensuel. Il assume le goût des pieds. Il reste suggestif, jamais explicite. Lucia est adulte.

## Portée

- Lucia seulement, en solo hors ligne. Les PNJ viendront plus tard.
- Un paquet VISE `packages/kiffeurs` en Luau : le menu en jeu fonctionne seul.
- Une app de bureau « Kiffeurs » (Tauri 2) : elle pilote le mod. Elle est facultative.
- 29 bijoux Kiffeurs : 23 bagues d'orteil et 6 chaînes de cheville, faits dans Blender, au pied gauche.
- Les images de l'app sont des photos prises dans le jeu, une par article. Aucun dessin.
- Un installeur Windows (`installeur/Kiffeurs.iss`, Inno Setup 6) et un guide (`guide/`). Il pose le mod dans chaque moteur qui a VISE, et l'app avec le guide dans `%LOCALAPPDATA%\Programs\Kiffeurs`. Kiffeurs n'a pas besoin de ReShade et ne l'installe pas.
- Interface et documentation en français et en anglais.

## Règles de sûreté

1. Le mod ne lit et n'écrit aucune adresse mémoire du jeu.
2. Il n'écrit jamais dans un fichier de sauvegarde du jeu.
3. Il part toujours de la tenue portée maintenant. Il ne change que les emplacements demandés.
4. Il garde la pièce d'origine de chaque emplacement et peut la remettre.
5. Il ne touche jamais au bracelet électronique de cheville (`71FA0D78`, `843B3916`).
6. Il ne fait rien si le personnage n'est pas Lucia, pendant un fondu, un changement de personnage, une chute, une mort ou en véhicule.
7. Une tenue qui n'arrive pas à charger est abandonnée après 8 s. Trois échecs de suite arrêtent la remise automatique.

## Canal entre l'app et le jeu

- App vers jeu : `%LOCALAPPDATA%\VISE\custom_menu_cmd.json`, écrit en une fois : `{"menu_id":"kiffeurs","k":"seq=12;toe=…;ank=…;hand=…;act=…"}`.
  Le mod ignore ce qui est déjà là à son démarrage, les `seq` déjà vus et les valeurs inconnues.
- Jeu vers app : le stockage du mod, `scripts\.data\kiffeurs.json` : état voulu, état porté, `ack`, message, battement.

## Critères d'acceptation

1. Choisir un vernis dans le menu le pose sur Lucia ; « Comme avant » remet la pièce d'origine, à l'identique.
2. Changer le vernis ne retire pas le bijou, et l'inverse.
3. Avec le bracelet électronique, le bijou est refusé avec un message.
4. Avec Jason, rien ne change ; le choix attend Lucia.
5. Après un changement de tenue ou un chargement, le choix revient seul si l'option est active.
6. Une partie sauvegardée avec un bijou se recharge sans Kiffeurs.
7. L'app et le menu montrent le même état.
8. Installer ajoute un seul dossier par moteur ; désinstaller le retire.

## Hypothèses

- Build 1.0.2.1, VISE 1.0.1 ou plus récent (paquets, ABI 1.1).
- Les vernis, manucures et chaînes d'origine existent déjà dans le jeu. Le mod les emprunte aux tenues d'autres modèles.
- Les 29 bijoux sont des objets ajoutés. Leur matière vient d'un objet du jeu, lu avec l'accord de l'utilisateur.
- Touche d'ouverture : `O`, modifiable (`NUM1`, `NUM3`, `SUBTRACT` ; zéro conflit avec les touches fonction de Tequila/VISE/ReShade/mods). Manette : `LB` + flèche bas.

## Risques

- Les couleurs de vernis neuves demandent une texture lue dans les archives du jeu. Cette lecture attend l'accord de l'utilisateur.
- Le dossier `stream` contient des données de matière tirées du jeu : à ne pas publier sans y réfléchir.
