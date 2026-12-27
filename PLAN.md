# Plan de Kiffeurs

Mis à jour le 2026-12-27. **Le mod et l'app sont faits** : voir `JOURNAL.md`, nuit du 27. Le tableau et les sections plus bas datent du 26 et restent comme historique.

## Reste à faire
1. **Mettre les 29 bijoux Blender dans le jeu.** `outils\bijoux_jeu.py` est prêt. Il lui faut un objet « donneur » lu dans les fichiers du jeu (`Prop_Am_Camera_Action_01a.#dr` et `am_electronics.#typ`). Lecture bloquée par le mode auto : accord de l'utilisateur nécessaire. Puis réglage de chaque bague dans le jeu.
2. Cinématique et mission, avec l'utilisateur.
3. Nouvelles couleurs (ambre, irisé) : même besoin de lire une texture du jeu.
4. Salon de beauté, PNJ.

## Étapes
| Étape | Contenu | Réussie si | État |
|---|---|---|---|
| 0. Sonde | Lire la tenue de Lucia, essayer vernis et chevillères | La différence se voit à l'écran | **Faite** : 12 vernis, 4 bijoux |
| 1. Ligne de commande | `kiffeurs list`, `set <vernis>`, `restore`, `status` ; `kiffeurs bijou list`, `set`, `remove` | `set` puis `restore` rendent l'état exact, même sans vernis au départ | À faire |
| 2. Fenêtre | Python, mêmes commandes, onglets « Vernis » et « Bijoux (bêta) », barre photo : zoom, capture, DLSS 5 | Même résultat que la ligne de commande ; une photo de près sort de la fenêtre | À faire |
| 3. Salon | Invite « Pédicure » près de la table d'ongles, caméra sur les pieds, chaussures retirées puis remises | On entre, choisit, paie et sort sans blocage | À faire |
| 4. Vrai onglet « Pieds » | Modifier le menu du salon en mémoire | À décider après l'étape 3 | Optionnel |

## Cette nuit (décidé par l'utilisateur le 2026-12-26 : « on fera ca cette nuit »)
Ordre proposé, temps de travail de Claude :
1. Fiabilité et persistance, sur la copie du profil : 30 à 40 min.
2. Ligne de commande : 20 à 30 min. Avant : historique Git local, sans `essai\data` ni `catalogue`.
3. Fenêtre avec la barre photo : 30 à 45 min.

L'essai du vernis ambre attend l'accord de l'utilisateur pour lire une texture du jeu.

### Tests de persistance, avec un vernis et une chevillère
- Sauvegarder puis recharger.
- Changer de tenue, puis revenir.
- Fermer le jeu, puis relancer.
- Passer à Jason, puis revenir à Lucia.
- Mourir et réapparaître à l'hôpital.
- Recharger sans Kiffeurs, comme après une désinstallation.
- Cinématique ou mission : avec l'utilisateur, il faut jouer.

Avant la première sauvegarde en jeu : copier `essai\data`, pour pouvoir repartir de zéro. Si le jeu n'enregistre pas le vernis, Kiffeurs garde le choix dans son propre fichier et le remet au chargement.

## Barre photo de la fenêtre (demande de l'utilisateur, 2026-12-26)
| Bouton | Commande du tube ShutterSix | À vérifier |
|---|---|---|
| Zoom : « Deux pieds », « Un pied », « Ongles », plus un curseur | `frame_subject` (distance, focale, angle, hauteur) | Essayé à 0,75 m en 50 mm. Plus près : netteté et position de chaque pied |
| Aperçu dans la fenêtre | `request_preview` (JPEG 1280 x 720) | Déjà utilisé pendant l'essai |
| Capture | `capture_raw` (PNG, EXR en option) | Pas encore utilisé pour Kiffeurs |
| DLSS 5 : éteint, en direct, à la capture seulement | `set_dlss5` (`mode` : `off`, `live`, `capture_only`) | `nvngx_dlssnr.dll` est dans `tequila\dlss`. Détection par ShutterSix et effet sur les ongles : à voir |

- ShutterSix doit être installé et le jeu lancé. Sinon, la barre photo est grisée et le reste de la fenêtre fonctionne.
- « Quitter le zoom » rend la caméra au jeu. Les réglages DLSS 5 d'avant sont remis à la fermeture, sans `persist`.
- Comparer une photo avec et sans DLSS 5 : le filtre peut changer la couleur du vernis.

## À régler dans l'étape 1
- Lister les pièces présentes, ne pas écrire les 12 vernis en dur : vus dans un seul lieu et une seule session.
- Changer de vernis avec une chevillère posée : garder ou recharger la tenue d'où vient le bijou.
- `restore` : vérifier aussi visage, coiffure, maquillage et saleté.
- Sauvegarder puis recharger, changer de tenue, marcher, cinématiques.
- Canal entre Python et le jeu : essayer le fichier d'échange de VISE (`vise-menu` n'est pas installé dans Tequila).
- Savoir ajouter un vernis, pas seulement échanger : l'erreur « No known kit » de Lucia Pedicure Studio semble venir de là.
- Ne pas utiliser F2, déjà pris par VISE.

## Idées ajoutées (non testées)
### Nouvelles couleurs
- Méthode : remplacer la texture d'un vernis en double (3 noirs, 1 blanc), donc environ 4 couleurs à la fois, lues au démarrage. Voir `docs\vise\tex.md`.
- Ce guide vise objets et armes, pas les pièces portées : à essayer. Le remplacement touche tous les personnages qui portent la pièce.
- Ordre : ambre d'abord, puis autres couleurs unies, nacré et pailleté, enfin l'iridescent (incertain, dépend de la matière de l'ongle).

### Bijoux d'orteils avec Blender
- Blender 5.3 est installé. Chaîne : Blender, OBJ, `stream_prop.py`, `.zdr`, puis `body_prop.luau`. Voir `docs\vise\props.md`.
- À vérifier : os des orteils, métal (selon l'objet donneur du jeu), masquage avec chaussures fermées. L'objet est rigide.
- Ordre : un anneau simple au gros orteil.

Ces deux idées demandent de lire une texture et un objet dans les fichiers du jeu : accord de l'utilisateur à demander avant.

## Mods existants
| Mod | Pieds | Limite |
|---|---|---|
| [Lucia Pedicure Studio](https://gta6-mods.fr/lucia-pedicure-studio/) | Menu de couleurs, zoom | « No known kit », sauvegarde abîmée avant la 1.1 |
| [ExtendedShops](https://github.com/iMex6K/ExtendedShops) | Onglet « Toenails », 15 chevillères pour Lucia | Licence stricte |
| [Leonida Outfitters](https://github.com/SirReborn/leonida-outfitters) | Orteils assortis à 9 motifs | Tous droits réservés |

Outil de base : [VISE](https://github.com/letilav0/VISE) (MIT).

## Bijoux de pied : sources (recherche du 2026-12-26)
Détail complet : `docs\recherche_bijoux_pied.md`.
- Le jeu a 3 pièces de cheville utilisables pour des femmes (chaîne, diamants, et la pièce de prison à ne jamais remplacer). Il faut environ 20 bijoux de plus.
- 24 bijoux listés : 10 bagues d'orteil et 14 chaînes ou chevillères.
- Bases gratuites trouvées : anneaux BlendSwap (CC0 et CC-BY), anneaux Sketchfab et OpenGameArt (CC-BY), une chaîne générée (CGTrader, royalty-free).
- Achats possibles : environ 73 $ pour les prix connus. Aucun achat n'est fait.
- Chaque bijou passe par `stream_prop.py` puis `body_prop.luau` (VISE). Pas encore testé.
- Aucun téléchargement fait. Il faut l'accord de l'utilisateur, fichier par fichier.

## Bagues d'orteil : 2e, 3e et gros orteil (mise à jour du 2026-12-26)
- Cible : 2e orteil, 3e orteil et gros orteil. Source de la cible : texte collé par l'utilisateur, non sourcé. À confirmer.
- Aucune bague d'orteil libre et téléchargeable, sous licence claire, n'a été trouvée. Il faut fabriquer. Détail : `docs\recherche_bijoux_pied.md`.
- Téléchargement : rien n'a été récupéré. BlendSwap exige une connexion. CGTrader renvoie HTTP 202 et probablement un compte. Il faut la connexion de l'utilisateur ou le navigateur intégré.
- Dimensions : à mesurer sur le pied de Lucia dans le jeu.
- Reçu : B01, bague fine BlendSwap (CC0, pinko). Fichier `modeles\telechargements\BlendSwap\Ring.zip`, non ouvert. Détail dans `docs\recherche_bijoux_pied.md`.
- Références visuelles et dimensions : `docs\references_bijoux_pied.md`. Recherche incomplète : 0 photo confirmée par orteil, dimensions non confirmées (sauf bagues de doigt, norme ISO). Reste : licences des fichiers et mesure de Lucia dans le jeu.
