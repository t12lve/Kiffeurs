(function () {
  'use strict';

  const I18N = {
    fr: {
      navNails: 'Ongles 3D',
      navFilm: 'Film',
      navJewels: 'Bijoux 3D',
      navManicures: 'Manucures',
      navFeet: 'Pieds',
      navCollection: 'Collection',
      navStudio: 'Studio 4K',
      navInstall: 'Installer',
      navDownload: 'Télécharger',
      heroHeadline: 'Au-delà<br>du détail.',
      heroObjectCap: '3D TEMPS RÉEL · COURONNE (GROS ORTEIL) · GLISSER POUR TOURNER',
      vaultHint: 'GLISSER POUR ORBITER · MOLETTE POUR ZOOMER',
      vaultSpin: 'Rotation',
      vaultReset: 'Recentrer',
      vaultKicker: 'VITRINE 3D INTERACTIVE · 29 MODÈLES .GLB',
      inspect3dBtn: 'Inspecter en 3D →',
      heroTag: 'v1.2.0 · 12 ONGLES LONGS 3D · 178 CHAUSSURES OUVERTES · TOUCHE O',
      heroLead: "12 ongles longs 3D (8 carrés &amp; 4 arrondis, un modèle par orteil), compatibles avec 178 chaussures ouvertes vérifiées (ongles courts assortis en peep-toe, pause auto sur fermées), reflets miroir RT/SSR .dgtex, 20 vernis, 29 bijoux 3D Blender, 34 manucures, 16 looks et app compagnon 4K DLSS 5 — zéro trace dans vos sauvegardes.",
      heroCta1: 'Télécharger v1.2.0',
      heroCtaFeet: 'Nouveautés v1.2',
      heroCtaFilm: '▶ Vidéo v1.2 (0:25)',
      heroCta2: 'Explorer les 125 pièces',
      filmBadge: 'FILM OFFICIEL · YOUTUBE · 0:56',
      filmBtn: 'Regarder le film',
      filmCap: 'FILM OFFICIEL DE LANCEMENT · 29 BIJOUX 3D, TIROIR O &amp; APP COMPAGNON 4K DLSS 5',
      filmLink: 'Voir sur YouTube ↗',
      film12Badge: 'NOUVEAUTÉS v1.2.0 · YOUTUBE · 0:25',
      film12Btn: 'Voir la mise à jour',
      film12Cap: "NOUVEAUTÉS v1.2.0 · 12 STYLES D'ONGLES 3D, 178 CHAUSSURES OUVERTES &amp; PEEP-TOE · 0:25",
      nailsLabel: 'NOUVEAUTÉ v1.2.0 · 9E ONGLET ONGLES 3D · 178 CHAUSSURES OUVERTES',
      nailsHeading: '12 ongles longs 3D.<br>Pieds nus &amp; talons ouverts.',
      nailsSub: "Douze styles sculptés sur mesure — 8 carrés nets et 4 arrondis doux (zéro griffes !) — avec un modèle 3D individuel par orteil. Ils restent actifs pieds nus et avec 178 chaussures ouvertes vérifiées, s'adaptent aux bouts peep-toe avec des ongles courts assortis et se mettent en pause automatiquement sur chaussures fermées.",
      nk1Title: '8 Carrés &amp; 4 Arrondis',
      nk1Text: 'French Blanc, Bleu Ciel, Bleu Roi Cristal, Rose Perlé &amp; Fleur, Bordeaux Verni, Corail Fleuri, Noir Carré, Nude Carré, Rubis, French, Rose &amp; Blanc Perle Arrondis.',
      nk2Title: 'Talons, sandales &amp; tongs',
      nk2Text: "Un modèle 3D par orteil (10 par style) calibré sur les profils réels des 178 chaussures ouvertes vérifiées du jeu. Pause automatique propre sur chaussures fermées.",
      nk3Title: 'Ongles courts assortis',
      nk3Text: "Lorsque certains orteils ne peuvent pas porter d'ongle long, un ongle court de la même couleur prend le relais pour éviter tout clipping.",
      nk4Title: 'Gel miroir &amp; zéro F1–F12',
      nk4Text: "Textures .dgtex RT/SSR pour un éclat gel sur tous les ongles (3D et d'origine), 3 nouveaux looks (16 au total) et nouvelle touche O sans conflit avec les lanceurs.",
      nailsLooksK: '3 NOUVEAUX LOOKS SIGNATURES (16 AU TOTAL)',
      nailsLooksV: 'French Diva (French Carrée + Chaîne Fine + Solitaire) · Nuit Royale (French Bleu Roi + Cœur + Couronne) · Perle &amp; Fleur (Rose Perlé + Rang de Perles + Fleur)',
      nailsKeyK: 'NOUVELLE TOUCHE TIROIR (9 ONGLETS)',
      nailsKeyV: 'Touche <code>O</code> par défaut (ou <code>NUM1</code>, <code>NUM3</code>, <code>SUBTRACT</code> dans Réglages) · Manette : <code>LB + Bas</code> · App compagnon <code>Kiffeurs.exe</code> : 7 onglets',
      ng1Cap: 'TALONS OUVERTS · BLANC PERLE ARRONDI (3D)',
      ng2Cap: 'SANDALES À TALONS · FRENCH CARRÉE (3D)',
      ng3Cap: 'STILETTOS LACÉS · BRILLANCE &amp; ALIGNEMENT',
      ng4Cap: 'ONGLES COURTS ASSORTIS · ZÉRO CLIPPING',
      ng5Cap: 'SPARTIATES PLATES · ROSE PERLÉ',
      ng6Cap: 'TONGS · CORAIL',
      ng7Cap: 'PIEDS NUS · CORAIL FLEURI (GROS ORTEIL DÉCORÉ)',
      ng8Cap: 'MACRO · NOIR CARRÉ &amp; REFLETS GEL MIROIR',
      nailsCtaVid: '▶ Voir la vidéo v1.2 sur YouTube',
      nailsCtaCat: 'Explorer les 12 styles dans le catalogue →',
      plateHeroLeft: 'BOUDOIR · 35MM DIRECT FLASH · CŒUR BATTANT &amp; CHAÎNE AU CŒUR (16:9 INTÉGRAL)',
      dictAside: 'n. m. (argot français) — celui qui savoure sans complexe. En anglais : Enjoyer, Connoisseur.',
      overviewHeading: 'Entre gens de goût.<br>Traité avec rigueur.',
      overviewSub: "Plutôt que des menus qui plantent sur « No known kit » ou altèrent vos sauvegardes, Kiffeurs applique une vraie ingénierie de studio au plaisir assumé du détail.",
      f1Title: "20 vernis d'orteils",
      f1Text: "De Nu au réveil et Blanc Draps Froissés à Rouge Adoration, Or Fétiche, Fuchsia Interdit et Noir Latex — chacun avec sa réplique bilingue.",
      f2Title: '29 bijoux 3D originaux',
      f2Text: "23 bagues d'orteil et 6 chaînes ou manchettes sculptées dans Blender, attachées aux os de Lucia pour suivre chaque pas.",
      f3Title: '12 ongles 3D &amp; 16 looks',
      f3Text: '12 ongles longs 3D (Carrés &amp; Arrondis, chaussures ouvertes &amp; pause auto sur fermées), 34 manucures assorties et 16 looks signatures en un clic.',
      f4Title: 'Zéro trace (.sav)',
      f4Text: "Aucune écriture mémoire ni modification de sauvegarde. Respecte le bracelet électronique du scénario et s'efface proprement à la désinstallation.",
      card1Kicker: 'PIÈCE MAÎTRESSE · BLENDER → RAGE',
      card1Title: '29 bijoux 3D.<br>Sculptés sur mesure.',
      card1Body: "Aucune texture empruntée : chaque anneau, serpent, couronne, cœur battant, rang de perles, payal à 22 grelots et manchette cloutée est un vrai modèle .zdr/.ztyp épinglé aux phalanges et à la cheville de Lucia.",
      card1Cta: 'Voir les 29 modèles',
      card2Kicker: 'ACCORDS PIEDS &amp; MAINS · 34 NAIL ARTS',
      card2Title: '34 manucures.<br>Deux angles mains.',
      card2Body: "Stiletto Rouge, Chrome Noir, Dentelle, French Tigre, Félin et Roses, French Baiser : assortissez les mains aux orteils en un clic et inspectez main droite ou main gauche en gros plan depuis l'onglet Boudoir.",
      card2Cta: 'Voir les manucures',
      handsKicker: 'LES MAINS · 34 MANUCURES &amp; 2 ANGLES CAMÉRA MAINS',
      handsHeading: "Jusqu'au bout<br>des doigts.",
      handsSub: "Parce qu'assortir les mains aux orteils est la base : trente-quatre manucures débloquées — stilettos, chromes, dentelles, motifs félins et french bicolores — visibles de près grâce aux angles dédiés Main droite et Main gauche.",
      hvStiletto: 'Stiletto Rouge',
      hvChrome: 'Chrome Noir',
      hvFelin: 'Félin et Roses',
      hvCarmin: 'Rouge Carmin',
      hfCamK: 'ANGLES BOUDOIR',
      hfCamV: 'Main droite · Main gauche',
      hfMatchK: 'ACCORD LOOKS',
      hfMatchV: 'Assortie aux 16 looks',
      handsMacroLabel: 'GROS PLANS NAIL ART (CLIQUER POUR OUVRIR DANS LE CATALOGUE)',
      hmDentelle: 'Dentelle',
      hmTigre: 'French Tigre',
      hmBaiser: 'French Baiser',
      hmGothique: 'Lettres Gothiques',
      hmLunes: 'Nuit de Lunes',
      hmCroco: 'Croco Nacré',
      pairLabel: 'MANUCURE ASSORTIE',
      pairOpen: 'Voir cette manucure →',
      jewelLabel: 'ORFÈVRERIE 3D · ATTACHEMENT SKEL_L_TOE10 / TOE20 / CALF',
      jewelHeading: "23 bagues d'orteil.<br>6 chaînes &amp; manchettes.",
      jewelSub: "Faites tourner librement les 29 vrais modèles Blender en 3D temps réel, puis découvrez la planche intégrale et les captures en jeu sans aucun recadrage.",
      sheetCap: 'PLANCHE INTÉGRALE DES 29 BIJOUX 3D BLENDER (SANS RECADRAGE)',
      trip2Cap: 'LA CAPTIVE · 35MM DIRECT FLASH · LA CAGE &amp; MANCHETTE CLOUTÉE',
      trip3Cap: 'CLOCHETTES · 35MM DIRECT FLASH · GRELOTS &amp; PAYAL 22 GRELOTS',
      tripReineCap: 'REINE DES GLACES · 35MM DIRECT FLASH · TRIPLE ANNEAU &amp; CHAÎNE DORÉE',
      feetLabel: 'NOUVEAUTÉ v1.1.0 · 8E ONGLET PIEDS · 4 PACKS HD .DGTEX',
      feetHeading: 'Détail des pieds v1.1.<br>Avant / Après.',
      feetSub: "Un nouvel onglet Pieds dans le tiroir O (désormais 8 onglets) et dans Kiffeurs.exe (avec 5 cartes d'aperçu 3D fluides). Quatre packs de textures HD .dgtex injectés sur les clés vérifiées de Lucia, plus des bascules peau instantanées compatibles tous lanceurs.",
      pkCleanTitle: 'Studio Propre',
      pkCleanText: 'Peau lissée et homogène, ongles nets et cuticules adoucies pour un rendu studio naturel.',
      pkDeepTitle: 'Ultra Détail',
      pkDeepText: 'Micro-reliefs de peau, plis de cheville et de talon ainsi que cuticules nettement renforcés.',
      pkSandTitle: 'Plage Sablée',
      pkSandText: 'Grains de sable de Vice Beach déposés sur les orteils et le dessus du pied.',
      pkDirtyTitle: 'Pieds Sales',
      pkDirtyText: 'Salissure urbaine ciblée sous la plante, la voûte et les talons (contact au sol 3D).',
      feetKeysK: '4 CLÉS .DGTEX VÉRIFIÉES (LUCIA)',
      feetLiveK: 'MODES LIVE (TOUS LANCEURS NATIVE &amp; CLASSIC)',
      feetLiveV: "Pieds nus (on/off) · Pieds propres · Peau satinée (0.45) · Pieds humides (0.90) · Jeu d'origine (stock) · Tout comme avant",
      ba1Cap: "AVANT / APRÈS · JEU D'ORIGINE VS STUDIO PROPRE (HD) VS ULTRA DÉTAIL (HD)",
      ba2Cap: 'AVANT / APRÈS · PLAGE SABLÉE (SAND) &amp; PIEDS SALES (DIRTY)',
      ba3Cap: 'MODES LIVE (PROPRE / SATINÉE 0.45 / HUMIDE 0.90) · TIROIR O (8 ONGLETS) · CORPS SEC VS HUMIDE',
      limitsLabel: 'TRANSPARENCE · LIMITES ASSUMÉES v1.1.0',
      lim1Title: "Pas d'éditeur de forme 3D",
      lim1Text: "Aucun morph slider ni déformation du maillage : la v1.1.0 affine la surface de peau, les normales, la rugosité et les cuticules via textures .dgtex et natives du jeu, sans remodeler la géométrie 3D rigged de Lucia.",
      lim2Title: 'Lanceur pour les packs .dgtex',
      lim2Text: "vise-textures.asi (VISE 1.2.0+ recommandé) exige DirectStorage ou lecture de fichiers (Tequila Classic, LMB, Darner, Anachronic). Tequila Native stubbe actuellement XCRDAPI.dll!DStorageGetFactory : seuls les modes instantanés y fonctionnent.",
      lim3Title: 'Particularités natives GTA VI',
      lim3Text: "Pieds humides ajoute aussi une légère brillance sur les épaules (_SET_PED_WETNESS_AMOUNT ; _SET_PED_VISUAL_WETNESS_RANGE(-2,2) a été retiré car il grisait la peau). Pieds Sales concentre la crasse sous la plante et les talons.",
      catHeading: '125 pièces.<br>Pieds &amp; mains.',
      catSub: "Alimenté directement par donnees/catalogue.json. Chaque pièce — looks, manucures, vernis et bijoux — affiche sa vraie photographie 1:1 prise en jeu.",
      surpriseBtn: 'Surprenez-moi',
      tabLooks: 'Looks signatures',
      tabNails: 'Ongles longs 3D',
      tabPolishes: "Vernis d'orteils",
      tabRings: "Bagues d'orteil",
      tabAnklets: 'Chaînes &amp; Manchettes',
      tabHands: 'Manucures',
      studioHeading: 'Second écran.<br>Studio 4K DLSS 5.',
      studioSub: "Pilotez tout depuis Kiffeurs.exe (Rust + Tauri 2) à côté du jeu, ajustez vos angles Boudoir au ras du sol et déclenchez vos clichés 4K via le pont ShutterSix.",
      stCompanion: 'App Compagnon',
      stDrawer: 'Tiroir O (en jeu)',
      stHand: 'Vue Main (Boudoir)',
      stReine: 'Reine des Glaces',
      stMacro: 'Bagues au ras du sol',
      stMotel: 'Vice City (Lucia)',
      installHeading: 'Quatre gestes.<br>Aucune trace.',
      installSub: 'Solo hors-ligne sur PC. Vos fichiers de sauvegarde restent 100 % intacts même après désinstallation.',
      step1: 'Fermez GTA VI. Vérifiez que <span class="mono-chip">VISE 1.2.0+</span> est actif dans votre lanceur (packs HD <span class="mono-chip">.dgtex</span> sur Tequila Classic, LMB, Darner ou Anachronic ; modes live sur Tequila Native).',
      step2: 'Lancez <span class="mono-chip">Kiffeurs-Setup-v1.2.0.exe</span> (ou extrayez <span class="mono-chip">Kiffeurs.zip</span> et ouvrez <span class="mono-chip">Installer.cmd</span>).',
      step3: 'Démarrez le jeu par le bouton JOUER du lanceur pour charger les 29 modèles 3D <span class="mono-chip">.zdr</span> et les textures <span class="mono-chip">.dgtex</span>.',
      step4: 'Appuyez sur <span class="mono-chip">O</span> avec Lucia à pied — ou lancez <span class="mono-chip">Kiffeurs.exe</span> sur un second écran.',
      dlBtn: 'Télécharger v1.2.0',
      srcBtn: 'Code source GitHub',
      reqNote: 'PRÉREQUIS : GTA VI 1.0.2.1 (PC) · VISE 1.2.0+ RECOMMANDÉ (PACKS .DGTEX)<br>LANCEURS .DGTEX : TEQUILA CLASSIC, LMB, DARNER, ANACHRONIC (LIVE UNIQUEMENT SUR NATIVE)<br>OPTIONNEL : SHUTTERSIX POUR PHOTO 4K DLSS 5 · SAUVEGARDES 100 % INTACTES',
      ctrlHeading: 'Clavier.<br>Manette XInput.',
      ctrlSub: 'La touche du tiroir est modifiable dans Réglages (<span class="mono-chip">O</span>, <span class="mono-chip">NUM1</span>, <span class="mono-chip">NUM3</span> ou <span class="mono-chip">SUBTRACT</span>).',
      thAction: 'ACTION',
      thKey: 'CLAVIER',
      kDown: 'LB + Bas', kArrows: 'Flèches', kPad: 'Croix', kEnter: 'Entrée', kSpace: 'Espace', kBack: 'Retour',
      thPad: 'MANETTE',
      cOpen: 'Ouvrir / Fermer le tiroir',
      cMove: 'Se déplacer dans la grille',
      cApply: 'Poser vernis, bijou ou look',
      cTab: 'Changer de rubrique (9 onglets)',
      cCam: "Tourner l'angle Boudoir",
      cFav: 'Coup de cœur',
      cClose: 'Fermer le tiroir',
      footerAbout: 'Suite pédicure, 29 bijoux de pied 3D originaux sculptés dans Blender, manucures et application compagnon second écran pour Lucia dans GTA VI solo hors-ligne.',
      fColProj: 'PROJET',
      fReleases: 'Téléchargements',
      fUpdateFilm: 'Vidéo v1.2.0 (YouTube)',
      fFilm: 'Film de lancement (YouTube)',
      fRepo: 'Dépôt GitHub',
      fSpec: 'Spécification',
      fColEco: 'ÉCOSYSTÈME',
      fTip: 'Soutenir',
      fColNav: 'INDEX',
      fLicense: 'KIFFEURS v1.2.0 · GPL-3.0-OR-LATER · ON SE SAIT · PAR T12LVE',
      fDisclaimer: 'MOD SOLO HORS-LIGNE NON OFFICIEL POUR GTA VI PC',
      badgeBlender: 'MODÈLE 3D BLENDER',
      badgeGame: 'PIÈCE DU JEU',
      badgeLook: 'LOOK SIGNATURE',
      badgeNail: 'ONGLES LONGS 3D',
      badgePolish: "VERNIS D'ORTEIL",
      badgeHand: 'MANUCURE',
      metaToe: 'Orteils',
      metaNail: 'Ongles 3D',
      metaAnk: 'Cheville',
      metaRing: 'Bagues',
      metaHand: 'Mains',
      metaNone: 'Aucune'
    },
    en: {
      navNails: '3D Nails',
      navFilm: 'Film',
      navJewels: '3D Jewels',
      navManicures: 'Manicures',
      navFeet: 'Feet',
      navCollection: 'Collection',
      navStudio: '4K Studio',
      navInstall: 'Install',
      navDownload: 'Download',
      heroHeadline: 'Beyond<br>the detail.',
      heroObjectCap: 'LIVE 3D · CROWN (BIG TOE) · DRAG TO ROTATE',
      vaultHint: 'DRAG TO ORBIT · SCROLL TO ZOOM',
      vaultSpin: 'Auto-spin',
      vaultReset: 'Reset view',
      vaultKicker: 'INTERACTIVE 3D VAULT · 29 .GLB MODELS',
      inspect3dBtn: 'Inspect in 3D →',
      heroTag: 'v1.2.0 · 12 3D LONG TOENAILS · 178 OPEN SHOES · PRESS O',
      heroLead: '12 custom 3D long toenails (8 square &amp; 4 rounded, one model per toe), compatible with 178 verified open-toe shoes (matching short nails in peep-toes, auto-pause on closed shoes), mirror-gloss RT/SSR .dgtex reflections, 20 polishes, 29 Blender 3D jewels, 34 manicures, 16 looks and 4K DLSS 5 companion app — zero save-file pollution.',
      heroCta1: 'Download v1.2.0',
      heroCtaFeet: "What's new in v1.2",
      heroCtaFilm: '▶ v1.2 Video (0:25)',
      heroCta2: 'Explore all 125 pieces',
      filmBadge: 'OFFICIAL FILM · YOUTUBE · 0:56',
      filmBtn: 'Watch the film',
      filmCap: 'OFFICIAL LAUNCH FILM · 29 3D JEWELS, IN-GAME O DRAWER &amp; 4K DLSS 5 COMPANION APP',
      filmLink: 'Watch on YouTube ↗',
      film12Badge: 'NEW IN v1.2.0 · YOUTUBE · 0:25',
      film12Btn: 'Watch the update',
      film12Cap: 'NEW IN v1.2.0 · 12 3D NAIL STYLES, 178 OPEN-TOE SHOES &amp; PEEP-TOE · 0:25',
      nailsLabel: 'NEW IN v1.2.0 · 9TH TAB: 3D NAILS · 178 OPEN SHOES',
      nailsHeading: '12 3D long toenails.<br>Barefoot &amp; open-toe heels.',
      nailsSub: 'Twelve custom-sculpted styles — 8 crisp square ends and 4 softly rounded (no claws!) — built one individual 3D model per toe. They stay active barefoot and across 178 verified open-toe shoes, switch to matching short nails on peep-toe gaps, and auto-pause cleanly on closed shoes.',
      nk1Title: '8 Square &amp; 4 Rounded',
      nk1Text: 'White French, Baby Blue French, Royal Blue Crystal, Pearl Blossom, Glossy Wine, Coral Floral, Glossy Black, Sheer Nude, Ruby, French, Soft Pink &amp; Pearl White Rounded.',
      nk2Title: 'Heels, sandals &amp; flip-flops',
      nk2Text: 'One 3D model per toe (10 per set) calibrated against real profiles of 178 verified open-toe shoes. Clean auto-pause when putting closed shoes back on.',
      nk3Title: 'Matching short nails',
      nk3Text: 'When a toe cannot carry a long 3D nail in an open or peep-toe shoe, a short nail in the exact same color steps in with zero clipping.',
      nk4Title: 'Mirror gloss &amp; zero F1–F12',
      nk4Text: 'RT/SSR .dgtex gloss overrides across 3D and vanilla nails, 3 new signature looks (16 total), and a conflict-free O hotkey replacing F11.',
      nailsLooksK: '3 NEW SIGNATURE LOOKS (16 TOTAL)',
      nailsLooksV: 'French Diva (White French + Fine Chain + Solitaire) · Royal Night (Royal Blue French + Heart Chain + Crown) · Pearl Blossom (Pearl Blossom + Pearl Anklet + Blossom Ring)',
      nailsKeyK: 'NEW DRAWER HOTKEY (9 TABS)',
      nailsKeyV: 'Default key <code>O</code> (rebind to <code>NUM1</code>, <code>NUM3</code>, <code>SUBTRACT</code> in Settings) · Controller: <code>LB + Down</code> · Companion <code>Kiffeurs.exe</code>: 7 tabs',
      ng1Cap: 'OPEN-TOE HEELS · PEARL WHITE ROUNDED (3D)',
      ng2Cap: 'STRAPPY HEELS · WHITE FRENCH SQUARE (3D)',
      ng3Cap: 'LACE-UP STILETTOS · GLOSS &amp; ALIGNMENT',
      ng4Cap: 'MATCHING SHORT NAILS · ZERO CLIPPING',
      ng5Cap: 'GLADIATOR SANDALS · PEARL BLOSSOM',
      ng6Cap: 'FLIP-FLOPS · CORAL',
      ng7Cap: 'BAREFOOT · CORAL FLORAL (BIG TOE ART)',
      ng8Cap: 'MACRO · GLOSSY BLACK &amp; MIRROR REFLECTIONS',
      nailsCtaVid: '▶ Watch v1.2 video on YouTube',
      nailsCtaCat: 'Browse all 12 styles in the catalogue →',
      plateHeroLeft: 'BOUDOIR · 35MM DIRECT FLASH · BEATING HEART &amp; HEART CHAIN (UNCROPPED 16:9)',
      dictAside: 'n. (French slang) — from kiffer, to savour without apology. Literally an Enjoyer or Connoisseur.',
      overviewHeading: 'For those who know.<br>Built with discipline.',
      overviewSub: 'Instead of menus throwing "No known kit" or touching your story saves, Kiffeurs brings studio-grade engineering to unapologetic detail.',
      f1Title: '20 toe polishes',
      f1Text: 'From Bare Morning and Crumpled Sheets to Worship Red, Fetish Gold, Forbidden Fuchsia and Latex Black — each with bilingual flavour copy.',
      f2Title: '29 original 3D jewels',
      f2Text: '23 toe rings and 6 ankle chains or cuffs sculpted in Blender, pinned to Lucia’s skeletal bones so they move cleanly with every stride.',
      f3Title: '12 3D nails &amp; 16 looks',
      f3Text: '12 custom 3D long toenails (Square &amp; Rounded, open-toe support &amp; auto-pause on closed shoes), 34 matching manicures, and 16 one-click signature looks.',
      f4Title: 'Zero save pollution',
      f4Text: 'No raw memory patching and zero writes to .sav files. Never replaces Lucia’s story ankle monitor and uninstalls without a trace.',
      card1Kicker: 'SIGNATURE CRAFT · BLENDER → RAGE',
      card1Title: '29 3D jewels.<br>Sculpted to measure.',
      card1Body: 'Not recycled textures: every band, coiled serpent, crown, beating heart, string of pearls, 22-bell payal and studded cuff is an original .zdr/.ztyp mesh pinned to Lucia’s toes and ankle.',
      card1Cta: 'View all 29 models',
      card2Kicker: 'MATCHING HANDS &amp; TOES · 34 NAIL ARTS',
      card2Title: '34 manicures.<br>Two hand angles.',
      card2Body: 'Red Stiletto, Black Chrome, Lace, Tiger French, Feline Roses, French Kiss: match Lucia’s hands to her toes in one click and inspect right or left hand up close from the Boudoir tab.',
      card2Cta: 'Explore manicures',
      handsKicker: 'THE HANDS · 34 MANICURES &amp; 2 DEDICATED HAND ANGLES',
      handsHeading: 'Down to every<br>fingertip.',
      handsSub: 'Because matching hands to toes is the baseline: thirty-four unlocked manicures — stilettos, black chrome, lace, feline prints and two-tone French tips — inspectable up close with dedicated Right Hand and Left Hand Boudoir cameras.',
      hvStiletto: 'Red Stiletto',
      hvChrome: 'Black Chrome',
      hvFelin: 'Feline Roses',
      hvCarmin: 'Carmine',
      hfCamK: 'BOUDOIR ANGLES',
      hfCamV: 'Right hand · Left hand',
      hfMatchK: 'LOOK PAIRING',
      hfMatchV: 'Matched to all 16 looks',
      handsMacroLabel: 'NAIL ART MACROS (CLICK TO INSPECT IN CATALOGUE)',
      hmDentelle: 'Lace',
      hmTigre: 'Tiger French',
      hmBaiser: 'French Kiss',
      hmGothique: 'Gothic Letters',
      hmLunes: 'Moon Night',
      hmCroco: 'Pearl Croc',
      pairLabel: 'PAIRED MANICURE',
      pairOpen: 'View manicure →',
      jewelLabel: '3D GOLDSMITHING · SKEL_L_TOE10 / TOE20 / CALF ATTACHMENT',
      jewelHeading: '23 toe rings.<br>6 chains &amp; cuffs.',
      jewelSub: 'Spin all 29 original Blender 3D models live in WebGL, then browse the complete uncropped contact sheet and direct 16:9 in-game captures.',
      sheetCap: 'COMPLETE 29 BLENDER 3D JEWELS CONTACT SHEET (UNCROPPED)',
      trip2Cap: 'THE CAPTIVE · 35MM DIRECT FLASH · THE CAGE &amp; STUDDED CUFF',
      trip3Cap: 'JINGLE · 35MM DIRECT FLASH · LITTLE BELLS &amp; 22-BELL PAYAL',
      tripReineCap: 'ICE QUEEN · 35MM DIRECT FLASH · TRIPLE RINGS &amp; GOLD ANKLET',
      feetLabel: 'NEW IN v1.1.0 · 8TH TAB: FEET · 4 HD .DGTEX PACKS',
      feetHeading: 'Foot Detail v1.1.<br>Before / After.',
      feetSub: 'A new Feet tab in both the O in-game drawer (now 8 tabs total) and Kiffeurs.exe (with 5 smooth 3D preview cards). Four HD .dgtex texture packs targeting Lucia’s verified foot keys, plus instant live skin toggles across all runners.',
      pkCleanTitle: 'Clean Studio',
      pkCleanText: 'Smooth, even skin tone with refined nails and softened cuticles for a natural studio finish.',
      pkDeepTitle: 'Ultra Detail',
      pkDeepText: 'Sharper micro-skin relief, ankle and heel creases, and crisp cuticle definition.',
      pkSandTitle: 'Sandy Beach',
      pkSandText: 'Vice Beach sand dusting visible across toes and the top ridges of the feet.',
      pkDirtyTitle: 'Dirty Soles',
      pkDirtyText: 'Grounded urban grime focused beneath soles, arches, and heels (3D ground contact).',
      feetKeysK: '4 VERIFIED .DGTEX KEYS (LUCIA)',
      feetLiveK: 'LIVE MODES (ALL RUNNERS — NATIVE &amp; CLASSIC)',
      feetLiveV: 'Barefoot (on/off) · Clean · Satin Sheen (0.45) · Wet Feet (0.90) · Vanilla (stock) · All as before',
      ba1Cap: 'BEFORE / AFTER · VANILLA VS CLEAN STUDIO (HD) VS ULTRA DETAIL (HD)',
      ba2Cap: 'BEFORE / AFTER · SANDY BEACH (SAND) &amp; DIRTY SOLES (DIRTY)',
      ba3Cap: 'LIVE MODES (CLEAN / SATIN 0.45 / WET 0.90) · O DRAWER (8 TABS) · DRY VS WET BODY',
      limitsLabel: 'TRANSPARENCY · HONEST LIMITATIONS v1.1.0',
      lim1Title: 'No 3D foot-shape editor',
      lim1Text: 'No morph sliders or mesh reshaping: v1.1.0 enhances skin surface, normal, roughness and cuticle detail via .dgtex textures and game natives rather than altering Lucia’s rigged 3D foot geometry.',
      lim2Title: 'Runner requirement for .dgtex',
      lim2Text: 'vise-textures.asi (VISE 1.2.0+ recommended) requires a DirectStorage or file-reading runner (Tequila Classic, LMB, Darner, Anachronic). Tequila Native currently stubs XCRDAPI.dll!DStorageGetFactory, so only live modes run there.',
      lim3Title: 'Minor GTA VI native quirks',
      lim3Text: 'Wet Feet also adds a light wet sheen on shoulders (_SET_PED_WETNESS_AMOUNT; _SET_PED_VISUAL_WETNESS_RANGE(-2,2) was removed after it greyed Lucia’s skin). Dirty Soles concentrates grime under soles and heels.',
      catHeading: '125 pieces.<br>Toes &amp; hands.',
      catSub: 'Powered directly by donnees/catalogue.json. Every piece — looks, manicures, toe polishes and jewels — displays its real uncropped 1:1 in-game photograph.',
      surpriseBtn: 'Surprise me',
      tabLooks: 'Signature looks',
      tabNails: '3D long nails',
      tabPolishes: 'Toe polishes',
      tabRings: 'Toe rings',
      tabAnklets: 'Chains &amp; Cuffs',
      tabHands: 'Manicures',
      studioHeading: 'Second screen.<br>4K DLSS 5 Studio.',
      studioSub: 'Control everything from Kiffeurs.exe (Rust + Tauri 2) beside the game, frame floor-level Boudoir angles, and shoot 4K stills over the ShutterSix bridge.',
      stCompanion: 'Companion App',
      stDrawer: 'In-Game O Drawer',
      stHand: 'Hand View (Boudoir)',
      stReine: 'Ice Queen (Daylight)',
      stMacro: 'Floor-Level Rings',
      stMotel: 'Vice City (Lucia)',
      installHeading: 'Four steps.<br>Zero trace.',
      installSub: 'Offline PC single-player. Your save files remain 100% vanilla even after uninstalling.',
      step1: 'Close GTA VI. Confirm <span class="mono-chip">VISE 1.2.0+</span> is active in your launcher (HD <span class="mono-chip">.dgtex</span> packs on Tequila Classic, LMB, Darner or Anachronic; live modes only on Tequila Native).',
      step2: 'Run <span class="mono-chip">Kiffeurs-Setup-v1.2.0.exe</span> (or extract <span class="mono-chip">Kiffeurs.zip</span> and run <span class="mono-chip">Installer.cmd</span>).',
      step3: 'Start the game via your launcher PLAY button so the 29 custom <span class="mono-chip">.zdr</span> 3D models and <span class="mono-chip">.dgtex</span> textures load.',
      step4: 'Press <span class="mono-chip">O</span> on foot as Lucia — or launch <span class="mono-chip">Kiffeurs.exe</span> on your second monitor.',
      dlBtn: 'Download v1.2.0',
      srcBtn: 'GitHub source code',
      reqNote: 'REQUIRES: GTA VI 1.0.2.1 (PC) · VISE 1.2.0+ RECOMMENDED (.DGTEX PACKS)<br>.DGTEX RUNNERS: TEQUILA CLASSIC, LMB, DARNER, ANACHRONIC (LIVE ONLY ON NATIVE)<br>OPTIONAL: SHUTTERSIX FOR 4K DLSS 5 · STORY SAVES REMAIN 100% VANILLA',
      ctrlHeading: 'Keyboard.<br>XInput Controller.',
      ctrlSub: 'Rebind the drawer key anytime in Settings (<span class="mono-chip">O</span>, <span class="mono-chip">NUM1</span>, <span class="mono-chip">NUM3</span> or <span class="mono-chip">SUBTRACT</span>).',
      thAction: 'ACTION',
      thKey: 'KEYBOARD',
      kDown: 'LB + Down', kArrows: 'Arrows', kPad: 'D-pad', kEnter: 'Enter', kSpace: 'Space', kBack: 'Backspace',
      thPad: 'CONTROLLER',
      cOpen: 'Open / Close drawer',
      cMove: 'Navigate the grid',
      cApply: 'Apply polish, jewel or look',
      cTab: 'Switch category (9 tabs)',
      cCam: 'Cycle Boudoir camera angle',
      cFav: 'Toggle favourite',
      cClose: 'Close drawer',
      footerAbout: 'Pedicure suite, 29 original Blender 3D foot jewels, manicures and second-screen desktop companion for Lucia in offline GTA VI single-player.',
      fColProj: 'PROJECT',
      fReleases: 'Downloads',
      fUpdateFilm: 'v1.2.0 Update Video (YouTube)',
      fFilm: 'Launch Film (YouTube)',
      fRepo: 'GitHub Repository',
      fSpec: 'Specification',
      fColEco: 'ECOSYSTEM',
      fTip: 'Support',
      fColNav: 'INDEX',
      fLicense: 'KIFFEURS v1.2.0 · GPL-3.0-OR-LATER · FOR THOSE WHO KNOW · BY T12LVE',
      fDisclaimer: 'UNOFFICIAL OFFLINE SINGLE-PLAYER MOD FOR GTA VI PC',
      badgeBlender: 'BLENDER 3D MODEL',
      badgeGame: 'IN-GAME PIECE',
      badgeLook: 'SIGNATURE LOOK',
      badgeNail: '3D LONG NAILS',
      badgePolish: 'TOE POLISH',
      badgeHand: 'MANICURE',
      metaToe: 'Toes',
      metaNail: '3D Nails',
      metaAnk: 'Ankle',
      metaRing: 'Rings',
      metaHand: 'Hands',
      metaNone: 'None'
    }
  };

  const STUDIO = {
    companion: {
      imgFr: 'assets/app-fr.jpg',
      imgEn: 'assets/app-en.jpg',
      w: 1280,
      h: 800,
      fr: {
        title: 'Application Compagnon Tauri 2',
        tag: 'KIFFEURS.EXE · RUST + TAURI 2 · 1280×800 INTÉGRAL',
        desc: "Synchronisée en direct avec le jeu par accusé de réception (ack), vraies photographies pour chaque pièce, mode Toujours devant et préparation de vos looks même jeu fermé."
      },
      en: {
        title: 'Tauri 2 Second-Screen Companion',
        tag: 'KIFFEURS.EXE · RUST + TAURI 2 · UNCROPPED 1280×800',
        desc: 'Live ack-verified two-way sync with the game, real in-game photography for every item, Always on Top toggle, and offline look planning.'
      }
    },
    drawer: {
      imgFr: 'assets/tiroir-fr.jpg',
      imgEn: 'assets/tiroir-en.jpg',
      w: 1600,
      h: 900,
      fr: {
        title: 'Le tiroir O directement en jeu',
        tag: '9 ONGLETS · BILINGUE FR / EN · 16:9 INTÉGRAL',
        desc: "Ouvrez le tiroir avec O (ou LB + Bas à la manette), parcourez les 20 vernis, 12 ongles longs 3D, 31 bagues, 12 chevilles, 34 manucures, l'onglet Pieds (4 packs HD + modes live) et 16 looks en direct à côté de Lucia."
      },
      en: {
        title: 'The O drawer right inside GTA VI',
        tag: '9 TABS · BILINGUAL EN / FR · UNCROPPED 16:9',
        desc: 'Open the drawer with O (or LB + D-pad Down), browse 20 polishes, 12 3D long nails, 31 rings, 12 anklets, 34 manicures, the Feet tab (4 HD packs + live modes) and 16 signature looks live beside Lucia.'
      }
    },
    hand: {
      img: 'assets/hand-stiletto.jpg',
      w: 1400,
      h: 1002,
      fr: {
        title: 'Vue Main Boudoir — Stiletto Rouge',
        tag: 'ANGLES MAIN DROITE &amp; MAIN GAUCHE · 34 MANUCURES · CADRAGE INTÉGRAL',
        desc: "Deux angles dédiés aux mains dans l'onglet Boudoir (Main droite et Main gauche) pour admirer chaque détail des 34 manucures — stilettos, chrome noir, dentelle, motifs léopard et french bicolores."
      },
      en: {
        title: 'Boudoir Hand Angle — Red Stiletto',
        tag: 'RIGHT HAND &amp; LEFT HAND ANGLES · 34 MANICURES · UNCROPPED',
        desc: 'Two dedicated hand angles inside the Boudoir tab (Right Hand and Left Hand) to inspect all 34 manicures up close — stilettos, black chrome, lace, feline roses and two-tone French tips.'
      }
    },
    reine: {
      img: 'assets/flash-reine-16x9.jpg',
      w: 1344,
      h: 756,
      fr: {
        title: 'Reine des Glaces — 35mm Direct Flash',
        tag: 'CAMÉRA BOUDOIR · TRIPLE ANNEAU &amp; CHAÎNE DORÉE · 16:9 INTÉGRAL',
        desc: "Six angles de pieds au ras du sol et deux angles de mains, zoom optique ×1 / ×1,5 / ×2 recadré sur un seul pied et lampe douce chaude activable à la demande pour les prises de nuit."
      },
      en: {
        title: 'Ice Queen — 35mm Direct Flash',
        tag: 'BOUDOIR CAMERA · TRIPLE RINGS &amp; GOLD ANKLET · UNCROPPED 16:9',
        desc: 'Six floor-level foot angles and two hand angles, smart ×1 / ×1.5 / ×2 single-foot optical zoom, and an on-demand warm Soft Lamp for night close-ups.'
      }
    },
    macro: {
      img: 'assets/feature-rings.jpg',
      w: 1600,
      h: 900,
      fr: {
        title: 'Bagues 3D au ras du sol &amp; Pont ShutterSix 4K',
        tag: 'SHUTTERSIX 3840×2160 DLSS 5 · ATTACHEMENT OS · 16:9 INTÉGRAL',
        desc: "Chaque modèle 3D est épinglé aux phalanges (SKEL_L_Toe10 / Toe20) et peut être photographié en 4K avec DLSS 5 Neural Rendering en un clic via le tube local de ShutterSix."
      },
      en: {
        title: 'Floor-level 3D rings &amp; 4K ShutterSix bridge',
        tag: 'SHUTTERSIX 3840×2160 DLSS 5 · BONE-PINNED · UNCROPPED 16:9',
        desc: 'Every 3D model is pinned directly to Lucia’s toe bones (SKEL_L_Toe10 / Toe20) and ready for 1-click 4K DLSS 5 Neural Rendering captures over ShutterSix’s local pipe.'
      }
    },
    motel: {
      img: 'assets/hero-right.jpg',
      w: 1600,
      h: 900,
      fr: {
        title: 'Discret pendant l’histoire',
        tag: 'SOLO HORS-LIGNE · REMISE AUTO ~0,8 S · 16:9 INTÉGRAL',
        desc: "En voiture, en chute, pendant un fondu ou quand vous jouez Jason, Kiffeurs patiente sagement et réapplique votre look (~0,8 s) dès que Lucia retrouve la terre ferme."
      },
      en: {
        title: 'Polite during story play',
        tag: 'OFFLINE SINGLE-PLAYER · ~0.8 S AUTO-REAPPLY · UNCROPPED 16:9',
        desc: 'In vehicles, during fades, or while playing as Jason, Kiffeurs waits quietly and reapplies your look (~0.8 s) the moment Lucia is back on foot.'
      }
    }
  };

  const HAND_VIEWS = {
    stiletto: {
      img: 'assets/hand-stiletto.jpg',
      fr: { tag: 'MANUCURE · ANGLE MAIN DROITE (BOUDOIR)', title: 'Stiletto Rouge', quote: '« Long, pointu, sans excuses. »' },
      en: { tag: 'MANICURE · RIGHT HAND ANGLE (BOUDOIR)', title: 'Red Stiletto', quote: '“Long, sharp, unapologetic.”' }
    },
    chrome: {
      img: 'assets/hand-chrome.jpg',
      fr: { tag: 'MANUCURE · FINITION MÉTALLIQUE', title: 'Chrome Noir', quote: '« Votre reflet, à ses pieds. »' },
      en: { tag: 'MANICURE · METALLIC FINISH', title: 'Black Chrome', quote: '“Your reflection, at her feet.”' }
    },
    felin: {
      img: 'assets/hand-felin.jpg',
      fr: { tag: 'MANUCURE · MOTIF LÉOPARD &amp; ROSES', title: 'Félin et Roses', quote: '« Elle ronronne. Parfois elle griffe. »' },
      en: { tag: 'MANICURE · LEOPARD &amp; ROSES', title: 'Feline Roses', quote: '“She purrs. Sometimes she claws.”' }
    },
    carmin: {
      img: 'assets/hand-carmin.jpg',
      fr: { tag: 'MANUCURE · LAQUE BRILLANTE', title: 'Rouge Carmin', quote: '« Assorti aux orteils. Forcément. »' },
      en: { tag: 'MANICURE · GLOSSY LACQUER', title: 'Carmine', quote: '“Matches her toes. Obviously.”' }
    }
  };

  const CAT = window.KIFFEURS_CATALOGUE;
  if (!CAT) return;

  let lang = 'fr';
  const params = new URLSearchParams(window.location.search);
  const urlLang = params.get('lang');
  const savedLang = (() => {
    try { return localStorage.getItem('kiffeurs_lang'); } catch (_) { return null; }
  })();
  if (urlLang === 'en' || urlLang === 'fr') lang = urlLang;
  else if (savedLang === 'en' || savedLang === 'fr') lang = savedLang;

  let activeCat = 'looks';
  let activeIndex = 2; // La Mariée Pieds Nus
  let activeStudio = 'companion';
  let activeHandView = 'stiletto';

  const els = {
    langBtns: document.querySelectorAll('[data-lang]'),
    menuToggle: document.getElementById('menuToggle'),
    mobileDrawer: document.getElementById('mobileDrawer'),
    handViewBtns: document.querySelectorAll('[data-hand-view]'),
    handHeroImg: document.getElementById('handHeroImg'),
    handHeroTag: document.getElementById('handHeroTag'),
    handHeroTitle: document.getElementById('handHeroTitle'),
    handHeroQuote: document.getElementById('handHeroQuote'),
    jumpHandBtns: document.querySelectorAll('[data-jump-hand]'),
    catTabs: document.querySelectorAll('[data-cat]'),
    grid: document.getElementById('catalogGrid'),
    previewImg: document.getElementById('previewImg'),
    previewTag: document.getElementById('previewTag'),
    previewTitle: document.getElementById('previewTitle'),
    previewQuote: document.getElementById('previewQuote'),
    previewPair: document.getElementById('previewPair'),
    previewMeta: document.getElementById('previewMeta'),
    surpriseBtn: document.getElementById('surpriseBtn'),
    studioBtns: document.querySelectorAll('[data-studio]'),
    studioImg: document.getElementById('studioImg'),
    studioTitle: document.getElementById('studioTitle'),
    studioTag: document.getElementById('studioTag'),
    studioDesc: document.getElementById('studioDesc')
  };

  function t(key) {
    return (I18N[lang] && I18N[lang][key]) || I18N.fr[key] || key;
  }

  function pad2(n) {
    return String(n).padStart(2, '0');
  }

  function lookupName(listName, id) {
    if (!id || id === 'none') return t('metaNone');
    const item = CAT[listName].find((x) => x.id === id);
    return item ? item[lang] : id;
  }

  function lookupColor(listName, id) {
    const item = CAT[listName].find((x) => x.id === id);
    return item ? item.c : null;
  }

  function renderPreview(catKey, idx) {
    const list = CAT[catKey];
    const item = list[idx] || list[0];
    if (!item) return;

    let badge = t('badgeLook');
    if (catKey === 'vernis') badge = t('badgePolish');
    else if (catKey === 'ongles') badge = t('badgeNail');
    else if (catKey === 'mains') badge = t('badgeHand');
    else if (catKey === 'bagues' || catKey === 'bijoux') badge = item.blender ? t('badgeBlender') : t('badgeGame');

    els.previewTag.textContent = `${badge} · ${pad2(idx + 1)} / ${pad2(list.length)}`;
    els.previewTitle.textContent = item[lang];

    const quote = catKey === 'looks'
      ? (lang === 'fr' ? item.sfr : item.sen)
      : (lang === 'fr' ? item.mfr : item.men);
    els.previewQuote.textContent = lang === 'fr' ? `« ${quote} »` : `“${quote}”`;

    if (item.img) {
      els.previewImg.src = item.img;
      els.previewImg.alt = item[lang];
    }

    els.previewMeta.innerHTML = '';
    if (els.previewPair) {
      els.previewPair.hidden = true;
      els.previewPair.innerHTML = '';
    }

    if (catKey === 'looks') {
      const handObj = CAT.mains.find((x) => x.id === item.hand);
      if (handObj && handObj.img && els.previewPair) {
        els.previewPair.hidden = false;
        const hImg = document.createElement('img');
        hImg.src = handObj.img;
        hImg.alt = handObj[lang];
        hImg.width = 480;
        hImg.height = 480;
        const info = document.createElement('div');
        info.innerHTML = `<span class="inspector__pair-k">${t('pairLabel')}</span><span class="inspector__pair-v">${handObj[lang]}</span>`;
        const jump = document.createElement('button');
        jump.type = 'button';
        jump.className = 'inspector__pair-link';
        jump.textContent = t('pairOpen');
        jump.addEventListener('click', () => jumpToManicure(handObj.id));
        info.appendChild(jump);
        els.previewPair.appendChild(hImg);
        els.previewPair.appendChild(info);
      }
      const rows = [
        { label: t('metaToe'), val: lookupName('vernis', item.toe), col: lookupColor('vernis', item.toe) },
        ...(item.nail ? [{ label: t('metaNail'), val: lookupName('ongles', item.nail), col: lookupColor('ongles', item.nail) }] : []),
        { label: t('metaAnk'), val: lookupName('bijoux', item.ank) },
        { label: t('metaRing'), val: lookupName('bagues', item.ring) },
        { label: t('metaHand'), val: lookupName('mains', item.hand) }
      ];
      rows.forEach((r) => {
        const div = document.createElement('div');
        div.className = 'meta-row';
        if (r.col) {
          const dot = document.createElement('span');
          dot.className = 'swatch-dot';
          dot.style.backgroundColor = r.col;
          div.appendChild(dot);
        }
        const txt = document.createElement('span');
        txt.textContent = `${r.label}: ${r.val}`;
        div.appendChild(txt);
        els.previewMeta.appendChild(div);
      });
    } else {
      if (item.c) {
        const div = document.createElement('div');
        div.className = 'meta-row';
        const d1 = document.createElement('span');
        d1.className = 'swatch-dot';
        d1.style.backgroundColor = item.c;
        div.appendChild(d1);
        if (item.c2) {
          const d2 = document.createElement('span');
          d2.className = 'swatch-dot';
          d2.style.backgroundColor = item.c2;
          div.appendChild(d2);
        }
        const txt = document.createElement('span');
        txt.textContent = item.c2 ? `${item.c} / ${item.c2}` : item.c;
        div.appendChild(txt);
        els.previewMeta.appendChild(div);
      }
      if (item.poses && item.poses.length) {
        const div = document.createElement('div');
        div.className = 'meta-row';
        div.textContent = `POSES: ${item.poses.join(' · ')}`;
        els.previewMeta.appendChild(div);
      }
      if (item.slug) {
        const btn3d = document.createElement('button');
        btn3d.type = 'button';
        btn3d.className = 'pill pill--dark pill--xs inspector__3d-btn';
        btn3d.textContent = t('inspect3dBtn');
        btn3d.addEventListener('click', () => {
          if (typeof window.openJewelInVault === 'function') {
            window.openJewelInVault(item.slug);
          }
        });
        els.previewMeta.appendChild(btn3d);
      }
    }
  }

  function renderCatalog() {
    const list = CAT[activeCat];
    const hasSwatch = activeCat === 'vernis' || activeCat === 'ongles' || activeCat === 'mains';
    els.grid.classList.remove('catalog-grid--swatches');
    els.grid.innerHTML = '';

    list.forEach((item, idx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'item-tile';
      btn.setAttribute('aria-pressed', idx === activeIndex ? 'true' : 'false');

      if (item.img) {
        const img = document.createElement('img');
        img.className = 'item-tile__img';
        img.src = item.img;
        img.alt = item[lang];
        img.width = 480;
        img.height = 480;
        img.loading = 'lazy';
        btn.appendChild(img);
      }

      const head = document.createElement('span');
      head.className = 'item-tile__head';
      if (hasSwatch && item.c) {
        const dot = document.createElement('span');
        dot.className = 'item-tile__dot';
        dot.style.backgroundColor = item.c;
        if (item.c2) {
          const half = document.createElement('span');
          half.className = 'item-tile__dot-half';
          half.style.backgroundColor = item.c2;
          dot.appendChild(half);
        }
        head.appendChild(dot);
      }
      const name = document.createElement('span');
      name.className = 'item-tile__name';
      name.textContent = item[lang];
      head.appendChild(name);
      btn.appendChild(head);

      const sub = document.createElement('span');
      sub.className = 'item-tile__sub';
      if (activeCat === 'bagues' || activeCat === 'bijoux') {
        sub.textContent = item.blender ? 'BLENDER 3D' : 'GTA VI';
      } else if (hasSwatch) {
        sub.textContent = item.c2 ? `${item.c} / ${item.c2}` : item.c;
      } else {
        sub.textContent = pad2(idx + 1);
      }
      btn.appendChild(sub);

      btn.addEventListener('click', () => {
        activeIndex = idx;
        els.grid.querySelectorAll('.item-tile').forEach((tile, i) => {
          tile.setAttribute('aria-pressed', i === idx ? 'true' : 'false');
        });
        renderPreview(activeCat, activeIndex);
      });

      els.grid.appendChild(btn);
    });

    renderPreview(activeCat, activeIndex);
  }

  function renderHandHero() {
    const entry = HAND_VIEWS[activeHandView];
    if (!entry || !els.handHeroImg) return;
    const copy = entry[lang];
    els.handHeroImg.src = entry.img;
    els.handHeroImg.alt = copy.title;
    if (els.handHeroTag) els.handHeroTag.innerHTML = copy.tag;
    if (els.handHeroTitle) els.handHeroTitle.textContent = copy.title;
    if (els.handHeroQuote) els.handHeroQuote.textContent = copy.quote;
    els.handViewBtns.forEach((b) => {
      b.setAttribute('aria-selected', b.dataset.handView === activeHandView ? 'true' : 'false');
    });
  }

  function jumpToManicure(handId) {
    const idx = CAT.mains.findIndex((x) => x.id === handId);
    if (idx < 0) return;
    activeCat = 'mains';
    activeIndex = idx;
    els.catTabs.forEach((b) => {
      b.setAttribute('aria-selected', b.dataset.cat === 'mains' ? 'true' : 'false');
    });
    renderCatalog();
    const sec = document.getElementById('collection');
    if (sec) sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function renderStudio() {
    const entry = STUDIO[activeStudio];
    if (!entry) return;
    const copy = entry[lang];
    const src = (entry.imgFr && entry.imgEn)
      ? (lang === 'fr' ? entry.imgFr : entry.imgEn)
      : entry.img;
    els.studioImg.src = src;
    els.studioImg.width = entry.w;
    els.studioImg.height = entry.h;
    els.studioImg.alt = copy.title;
    els.studioTitle.textContent = copy.title;
    els.studioTag.textContent = copy.tag;
    els.studioDesc.textContent = copy.desc;

    els.studioBtns.forEach((b) => {
      b.setAttribute('aria-pressed', b.dataset.studio === activeStudio ? 'true' : 'false');
    });
  }

  function applyLanguage(nextLang) {
    lang = nextLang;
    document.documentElement.lang = lang;
    try { localStorage.setItem('kiffeurs_lang', lang); } catch (_) {}

    document.title = lang === 'fr'
      ? "KiFFEURS v1.2.0 — Ongles Longs 3D, Vernis, 29 Bijoux 3D, Packs Pieds HD & App Compagnon (GTA VI)"
      : 'KiFFEURS v1.2.0 — 3D Long Toenails, Pedicure, 29 Original 3D Jewels & Companion App (GTA VI)';

    els.langBtns.forEach((b) => {
      b.setAttribute('aria-pressed', b.dataset.lang === lang ? 'true' : 'false');
    });

    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.getAttribute('data-i18n');
      if (I18N[lang][key]) el.innerHTML = I18N[lang][key];
    });

    renderHandHero();
    renderCatalog();
    renderStudio();
    window.dispatchEvent(new CustomEvent('kiffeurs:lang', { detail: lang }));
  }

  els.handViewBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      activeHandView = btn.dataset.handView;
      renderHandHero();
    });
  });

  els.jumpHandBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      jumpToManicure(btn.dataset.jumpHand);
    });
  });

  els.langBtns.forEach((b) => {
    b.addEventListener('click', () => {
      if (b.dataset.lang !== lang) applyLanguage(b.dataset.lang);
    });
  });

  if (els.menuToggle && els.mobileDrawer) {
    els.menuToggle.addEventListener('click', () => {
      const open = els.mobileDrawer.classList.toggle('is-open');
      els.menuToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    els.mobileDrawer.querySelectorAll('a').forEach((a) => {
      a.addEventListener('click', () => {
        els.mobileDrawer.classList.remove('is-open');
        els.menuToggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  els.catTabs.forEach((tab) => {
    tab.addEventListener('click', () => {
      activeCat = tab.dataset.cat;
      activeIndex = activeCat === 'looks' ? 2 : 0;
      els.catTabs.forEach((b) => {
        b.setAttribute('aria-selected', b.dataset.cat === activeCat ? 'true' : 'false');
      });
      renderCatalog();
    });
  });

  if (els.surpriseBtn) {
    els.surpriseBtn.addEventListener('click', () => {
      const list = CAT[activeCat];
      if (!list || list.length < 2) return;
      let next = activeIndex;
      while (next === activeIndex) next = Math.floor(Math.random() * list.length);
      activeIndex = next;
      els.grid.querySelectorAll('.item-tile').forEach((tile, i) => {
        tile.setAttribute('aria-pressed', i === activeIndex ? 'true' : 'false');
      });
      renderPreview(activeCat, activeIndex);
    });
  }

  els.studioBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      activeStudio = btn.dataset.studio;
      renderStudio();
    });
  });

  document.querySelectorAll('[data-youtube]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const id = btn.dataset.youtube;
      if (!id) return;
      const iframe = document.createElement('iframe');
      iframe.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
      iframe.title = btn.getAttribute('aria-label') || 'KiFFEURS Launch Film';
      iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      iframe.referrerPolicy = 'strict-origin-when-cross-origin';
      iframe.allowFullscreen = true;
      btn.replaceWith(iframe);
    });
  });

  applyLanguage(lang);
})();
