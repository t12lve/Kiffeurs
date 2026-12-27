# Journal consolidé des téléchargements — 2026-12-26

- **Projet** : Kiffeurs (mode pédicure & bijoux de pied pour Lucia, GTA VI)
- **Date de vérification** : 2026-12-26
- **Vérificateur** : `verifier` (script Python en lecture seule, recalcul SHA-256, contrôle magic bytes / structure binaire / CRC ZIP / PIL, détection doublons internes, inter-dossiers et vs baselines existantes `bijoux_pied\` v1 + `BlendSwap\Ring.zip`)
- **Logs sources** :
  - [`modeles/references/bijoux_pied_v2/LOG_REFS.md`](../modeles/references/bijoux_pied_v2/LOG_REFS.md) & [`SOURCES.txt`](../modeles/references/bijoux_pied_v2/SOURCES.txt)
  - [`modeles/telechargements/bagues/LOG_BAGUES.md`](../modeles/telechargements/bagues/LOG_BAGUES.md)
  - [`modeles/telechargements/chaines_chevillieres/LOG_CHAINES.md`](../modeles/telechargements/chaines_chevillieres/LOG_CHAINES.md)

---

## 1. Résumé global (audit indépendant)

| Catégorie | Dossier | Fichiers primaires | Validés | Rejetés / Corrompus | Doublons exacts | Volume exact (octets) | Volume (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Références images v2 | `modeles/references/bijoux_pied_v2/` | 25 images | **25** | 0 | 0 (vs interne & v1 21 fichiers) | 28 027 394 | 26,73 |
| Modèles 3D bagues | `modeles/telechargements/bagues/` | 21 `.stl` (15 items) | **21** | 0 | 0 (vs interne, inter-dossiers & `Ring.zip`) | 57 447 743 | 54,79 |
| Chaînes, chevillères, breloques | `modeles/telechargements/chaines_chevillieres/` | 30 `.zip` (48 `.stl`/`.obj` internes) | **30** | 0 | 0 (vs interne, inter-dossiers & `Ring.zip`) | 61 527 516 | 58,68 |
| **TOTAL** | — | **76 fichiers primaires** | **76** | **0** | **0** | **147 002 653** | **140,19** |

> **Contrôles supplémentaires validés** :
> - Baselines existantes intactes : `bijoux_pied\` v1 (21 fichiers hors `SOURCES.txt`) et `telechargements\BlendSwap\Ring.zip` (`6df8e27fe11b…`, 372 419 octets) — **0 collision SHA-256** et **0 collision de nom**.
> - Métadonnées `bagues\` : **15/15** `LICENSE_INFO.txt` présents avec licence + auteur. (20 fichiers `ORIG_LICENSE.txt` / `ORIG_README.txt` d'origine conservés, soit +91 707 octets, portant le dossier à 57 539 450 octets hors `LOG_BAGUES.md`. Note triviale : `10_solitaire_ring_01/ORIG_LICENSE.txt` et `11_solitaire_ring_02/ORIG_LICENSE.txt` sont identiques car même auteur/licence.)
> - Intégrité interne `chaines_chevillieres\` : **30/30** CRC ZIP OK (`testzip() is None`), **48/48** modèles `.stl`/`.obj` internes valides, aucune page HTML d'erreur.
> - Sécurité `.blend` : **aucun `.blend` ouvert ni exécuté** dans Blender. `hassanziah-byte__chainsmith__main.zip` contient `chainsmith-main/extension/chainsmith.blend` compressé au format Zstandard (`28 b5 2f fd`, standard Blender 3.0+/5.x), non exécuté.
> - Licences conformes : **aucune licence NC/ND/AGPL** téléchargée. Répartition : CC0 / Public Domain (25), CC-BY 2.0 (2), CC-BY-4.0 (35), CC-BY-SA-3.0 (12), GPL-3.0 / GPL-3.0-or-later (2).

---

## 2. Fichiers validés — Références images v2 (`modeles/references/bijoux_pied_v2/`)

| Fichier | Dimensions / Format | Octets | SHA-256 (16) | Licence | Auteur / Source | Catégorie |
|---|---|---:|---|---|---|---|
| `ov_81e1c76a_sparkle_toes_(1).jpg` | 500x375 JPEG | 36 704 | `cd9d038785478a43` | CC-BY 2.0 | awesomnesslol666 (Openverse / Flickr) | `bague_orteil` |
| `ov_eba187aa_sparkely_toes_in_flip_flops_(3).jpg` | 500x375 JPEG | 42 803 | `55d4cc18fcb3b896` | CC-BY 2.0 | awesomnesslol666 (Openverse / Flickr) | `bague_orteil` |
| `ov_met_f83f25_Toe_Ring_with_Two_Rectangular_Bezels.jpg` | 800x290 JPEG | 70 384 | `2b617e0b07cc3da7` | CC0 | Met Museum (via Openverse) | `bague_orteil` |
| `ov_rawp_f67413_Toe_Rings.webp` | 1024x648 WEBP | 324 262 | `5413b026b9a67e71` | CC0 | clevelandart (Openverse / Rawpixel) | `bague_orteil` |
| `ov_rawp_e6bd67_Toe_Ring.webp` | 1024x919 WEBP | 305 584 | `14a24101b6f68739` | CC0 | clevelandart (Openverse / Rawpixel) | `bague_orteil` |
| `ov_word_77acf8_Colorful_legs_adorned_with_anklets,_dancing_in_th.jpg` | 1408x2048 JPEG | 418 853 | `c377f6c750025cdf` | CC0 | Rashi Gupta (Openverse / WordPress) | `chevillere` |
| `ov_word_368b32_Two_female_wearing_red_sarees_and_red_slippers,_f.jpg` | 1536x2048 JPEG | 1 042 242 | `7a5f02a967b77c31` | CC0 | Sumi Subedi (Openverse / WordPress) | `chevillere` |
| `ov_met_6ce9dd_Anklet,_One_of_a_Pair.jpg` | 4000x2666 JPEG | 9 945 064 | `f0d987462433da40` | CC0 | Met Museum (via Openverse) | `chevillere` |
| `ov_met_41cdc9_Anklet.jpg` | 4000x2668 JPEG | 1 940 735 | `6c81fea53c95b9fb` | CC0 | Met Museum (via Openverse) | `chevillere` |
| `ov_met_e87262_Anklet,_One_of_a_Pair.jpg` | 3786x1267 JPEG | 476 382 | `1403462adea520c4` | CC0 | Met Museum (via Openverse) | `chevillere` |
| `ov_met_dd4fc8_Anklet,_One_of_a_Pair.jpg` | 4000x2667 JPEG | 9 646 014 | `0de2aa8a39ce9e9a` | CC0 | Met Museum (via Openverse) | `chevillere` |
| `ov_met_c3f399_Anklet.jpg` | 1500x885 JPEG | 230 752 | `d27150f8f2f7e040` | CC0 | Met Museum (via Openverse) | `chevillere` |
| `ov_met_f784c2_Anklet,_One_of_a_Pair.jpg` | 4000x3180 JPEG | 1 043 586 | `817bcccbe1adfd92` | CC0 | Met Museum (via Openverse) | `chevillere` |
| `cma_456955_Royal_ceremonial_beadwork_anklet_(izitsaba).jpg` | 900x480 JPEG | 213 811 | `b7c021d483708f4d` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |
| `cma_456953_Royal_ceremonial_beadwork_anklet_(izitsaba).jpg` | 900x480 JPEG | 217 948 | `71092c28b71e9e7b` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |
| `cma_96469_Anklet.jpg` | 900x628 JPEG | 208 762 | `6af47012979664aa` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |
| `cma_96667_Anklet.jpg` | 900x715 JPEG | 155 881 | `c8235b95ad9e6995` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |
| `cma_96668_Anklet.jpg` | 900x711 JPEG | 154 025 | `488ed5674018cebb` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |
| `cma_96198_Anklet,_or_Kara.jpg` | 900x769 JPEG | 182 876 | `64df31d1ae2a55e6` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |
| `cma_96657_Toe-ring.jpg` | 900x668 JPEG | 168 073 | `89a5d6828e75f57d` | CC0 (CMA) | Cleveland Museum of Art | `bague_orteil_musee` |
| `cma_96452_Toe_Ring.jpg` | 900x808 JPEG | 182 842 | `274ff6173b72db2b` | CC0 (CMA) | Cleveland Museum of Art | `bague_orteil_musee` |
| `cma_96460_Toe_Rings.jpg` | 900x569 JPEG | 184 055 | `7ceac0ec56127912` | CC0 (CMA) | Cleveland Museum of Art | `bague_orteil_musee` |
| `cma_168197_Bangle.jpg` | 1263x825 JPEG | 527 243 | `f5646ac6984af2ec` | CC0 (CMA) | Fortunato Pio Castellani Firm (CMA) | `manchette_bangle` |
| `cma_96540_Wristlet_or_Anklet_for_Children.jpg` | 900x712 JPEG | 157 871 | `ef66fed2ec83d8bf` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |
| `cma_96539_Wristlet_or_Anklet_for_Children.jpg` | 900x687 JPEG | 150 642 | `18b2b67cf0a67b08` | CC0 (CMA) | Cleveland Museum of Art | `chevillere_musee` |

*(Note : `ov_met_f83f25_Toe_Ring_with_Two_Rectangular_Bezels.jpg` a une hauteur de 290 px mais une largeur de 800 px — ratio panoramique normal pour une bague d'orteil photographiée à plat, exploitabilité bonne.)*

---

## 3. Fichiers validés — Modèles 3D bagues (`modeles/telechargements/bagues/`)

| Fichier | Format / Structure | Octets | SHA-256 (16) | Licence | Auteur | Source (Internet Archive) |
|---|---|---:|---|---|---|---|
| `01_simple_ring_jewelry/R00150.stl` | STL binaire (136 246 tris) | 6 812 384 | `4a63a23b1918302b` | CC-BY-4.0 | Jewelry Models | `thingiverse-2034714` |
| `02_wedding_ring_body3d/Ring_19.5.stl` | STL binaire (6 422 tris) | 321 184 | `51648401e4041208` | CC-BY-4.0 | BODY 3D | `thingiverse-2695424` |
| `03_wedding_gold_ring_ktwr05/STL-Wedding_Gold_Ring_KTWR05_by_KTkaRAJ.stl` | STL binaire (330 856 tris) | 16 542 884 | `0974b69288c1333d` | CC-BY-SA-3.0 | Pardeep kumar (KTkaRAJ) | `thingiverse-3837793` |
| `04_twist_ring_pd/twist_ring_half.stl` | STL ASCII | 731 867 | `86713bf504164006` | Public Domain | Frank Davies (fdavies) | `thingiverse-9307` |
| `05_twist_ring_tommigra/anello_torsione.stl` | STL ASCII | 4 037 280 | `c76268ae2b6a338b` | CC-BY-4.0 | tommaso grassi | `thingiverse-1343589` |
| `06_spiral_ring/spiral_ring.stl` | STL binaire (22 432 tris) | 1 121 684 | `4d14f3778aa8fe64` | CC-BY-SA-3.0 | Minna Peltonen | `thingiverse-2583918` |
| `07_entangled_double_spiral_ring/ring2.stl` | STL binaire (99 616 tris) | 4 980 884 | `57ff6747e1a8d701` | CC-BY-SA-3.0 | Lars Seimetz | `thingiverse-956237` |
| `08_double_ring_stones/anello.stl` | STL binaire (18 886 tris) | 944 384 | `459d1fb93884c599` | CC-BY-4.0 | Tiberio Frisina | `thingiverse-3806043` |
| `08_double_ring_stones/diamante_grande.stl` | STL binaire (108 tris) | 5 484 | `a49a5916b337f8e6` | CC-BY-4.0 | Tiberio Frisina | `thingiverse-3806043` |
| `08_double_ring_stones/diamante_piccolo.stl` | STL binaire (108 tris) | 5 484 | `2614c50408a78915` | CC-BY-4.0 | Tiberio Frisina | `thingiverse-3806043` |
| `08_double_ring_stones/pietra_grande.stl` | STL binaire (12 088 tris) | 604 484 | `b5e1f534db1eade7` | CC-BY-4.0 | Tiberio Frisina | `thingiverse-3806043` |
| `08_double_ring_stones/pietra_piccola.stl` | STL binaire (12 082 tris) | 604 184 | `1fdcd9a9ecb463c5` | CC-BY-4.0 | Tiberio Frisina | `thingiverse-3806043` |
| `09_double_ring/double_ring.stl` | STL binaire (17 854 tris) | 892 784 | `3b6583b79bf95e77` | CC-BY-4.0 | Yarden Eilat | `thingiverse-1957500` |
| `10_solitaire_ring_01/Matching_Solitaire_01-01.stl` | STL binaire (106 216 tris) | 5 310 884 | `6293c6d842ba8af5` | CC-BY-4.0 | Yusri Yusof | `thingiverse-4702008` |
| `10_solitaire_ring_01/Matching_Solitaire_01-02.stl` | STL binaire (53 980 tris) | 2 699 084 | `91660ef0e9f77b30` | CC-BY-4.0 | Yusri Yusof | `thingiverse-4702008` |
| `11_solitaire_ring_02/Matching_Solitaire_02-01.stl` | STL binaire (124 234 tris) | 6 211 784 | `c50b04efee19f855` | CC-BY-4.0 | Yusri Yusof | `thingiverse-4702017` |
| `11_solitaire_ring_02/Matching_Solitaire_02-02.stl` | STL binaire (90 518 tris) | 4 525 984 | `1bf6dcbd4368f0cc` | CC-BY-4.0 | Yusri Yusof | `thingiverse-4702017` |
| `12_single_diamond_ring/singlediamondstelring.stl` | STL binaire (1 902 tris) | 95 184 | `3ded05db08cd8e45` | CC-BY-4.0 | Tuomas Santakallio | `thingiverse-1067053` |
| `13_three_diamond_ring/diamond3ring.stl` | STL binaire (1 666 tris) | 83 384 | `55397aa1ebb4c44e` | CC-BY-4.0 | Tuomas Santakallio | `thingiverse-1067025` |
| `14_heart_ring/heart_ring.stl` | STL binaire (332 tris) | 16 684 | `db037c16aa037a72` | CC-BY-4.0 | Fab Lab | `thingiverse-1258896` |
| `16_signet_snake_heart_ring/snakering.stl` | STL binaire (17 994 tris) | 899 784 | `ebfe31cc27fb4d70` | CC-BY-4.0 | Ellen Timmerman | `thingiverse-3526215` |

---

## 4. Fichiers validés — Chaînes, chevillères, manchettes & breloques (`modeles/telechargements/chaines_chevillieres/`)

| Archive ZIP | Sous-dossier | Octets | SHA-256 (16) | Licence | Auteur / Source |
|---|---|---:|---|---|---|
| `hassanziah-byte__chainsmith__main.zip` | `01_generateurs_blender_openscad` | 7 518 542 | `84d92e751ac3a4f1` | GPL-3.0-or-later | `hassanziah-byte/chainsmith` (GitHub) |
| `jmarsik__geometry_bracelet_ring_1__master.zip` | `01_generateurs_blender_openscad` | 11 196 240 | `87fdb44807ffcdfe` | GPL-3.0 | `jmarsik/geometry_bracelet_ring_1` (GitHub) |
| `jmcpheron__counted-out-pi__main.zip` | `01_generateurs_blender_openscad` | 1 228 210 | `b795ddf0a4dfe5ee` | CC-BY-4.0 | `jmcpheron/counted-out-pi` (GitHub) |
| `thingiverse-1007865__Improved_cable_chain_link_1007865.zip` | `02_maillons_chain_links` | 61 171 | `d9bfa262b8dda830` | CC0-1.0 | Julio Guizado (IA) |
| `thingiverse-2249268__cable_chain_link_remixed_2249268.zip` | `02_maillons_chain_links` | 274 243 | `fb73b574a6157b39` | CC-BY-4.0 | Chris Molloy (IA) |
| `thingiverse-2170083__Single_Chain_Link_2170083.zip` | `02_maillons_chain_links` | 60 246 | `4d044d4c396b6b0f` | CC-BY-4.0 | Anton Gabrie (IA) |
| `thingiverse-1011796__single_chain_link_1011796.zip` | `02_maillons_chain_links` | 1 587 | `903a16b42a70c49c` | CC-BY-SA-3.0 | jeff slomba (IA) |
| `thingiverse-2441770__Necklace_chain_2441770.zip` | `03_chaines_bracelets` | 122 174 | `048f69d6d41d370a` | CC-BY-4.0 | Douglas Fisher (IA) |
| `thingiverse-2422739__Chain_Bracelet_2422739.zip` | `03_chaines_bracelets` | 231 328 | `0c2927a752676ff4` | CC-BY-SA-3.0 | Douglas Fisher (IA) |
| `thingiverse-2406210__Bracelet_2406210.zip` | `03_chaines_bracelets` | 1 165 665 | `7e54444e9cec2bdf` | CC-BY-4.0 | James Taylor (IA) |
| `thingiverse-1295229__Bracelet_Chain_1295229.zip` | `03_chaines_bracelets` | 6 663 611 | `bd8f8b7d71f00214` | CC-BY-4.0 | Toby Young (IA) |
| `thingiverse-10330__Pin_Chain_Bracelet_10330.zip` | `03_chaines_bracelets` | 35 801 | `c2b2d1a4a4af462f` | CC-BY-4.0 | Tony Buser (IA) |
| `thingiverse-10363__Pin_Chain_Bracelet_with_variable_width_10363.zip` | `03_chaines_bracelets` | 78 309 | `7873f8049a106905` | CC-BY-4.0 | Gian Pablo Villamil (IA) |
| `thingiverse-117435__117435.zip` | `04_chevilleres_anklets` | 1 491 901 | `47782b17183790c9` | CC-BY-4.0 | thirftynick27 (IA) |
| `thingiverse-88965__Georgies_anklet_88965.zip` | `04_chevilleres_anklets` | 316 139 | `8ba5657b8caf165c` | CC-BY-SA-3.0 | Neil Gray (IA) |
| `thingiverse-2318757__Pierced_Bangle_Bracelet_2318757.zip` | `05_manchettes_bangles_cuffs` | 186 664 | `d584cb8f5d0dfa1f` | CC-BY-4.0 | Henry Arnold (IA) |
| `thingiverse-4965846__Cuff_bracelet_with_hole_to_attach_5.5_mm_snap_button_Ginger_Snaps_4965846.zip` | `05_manchettes_bangles_cuffs` | 259 995 | `0a1aa9fc80bc8c39` | CC-BY-SA-3.0 | Karen Brady (IA) |
| `thingiverse-1518235__All_That_Is_Lost_Spiral_Poem_Bracelet_Mark_2_1518235.zip` | `05_manchettes_bangles_cuffs` | 254 038 | `06dec0892d0db4fd` | CC-BY-4.0 | Nikki Robertson (IA) |
| `thingiverse-2144232__Heart_Pendant_2144232.zip` | `06_breloques_coeur_heart` | 96 619 | `dc01104deb20c3a9` | CC-BY-4.0 | calla wagorn (IA) |
| `thingiverse-1274654__1274654.zip` | `06_breloques_coeur_heart` | 9 241 829 | `0c7f1cc27257fc6b` | CC-BY-4.0 | Aljaz Klancnik (IA) |
| `thingiverse-2666153__Shimme__Heart_Charm_2666153.zip` | `06_breloques_coeur_heart` | 80 072 | `670b3e8edc5e8852` | CC-BY-SA-3.0 | Super Spudz (IA) |
| `thingiverse-102803__102803.zip` | `06_breloques_coeur_heart` | 95 989 | `49ace6c17fdbee9f` | CC-BY-SA-3.0 | meganlu (IA) |
| `thingiverse-463867__The_illusionist_heart_pendant_463867.zip` | `06_breloques_coeur_heart` | 38 686 | `f72c29a573fb2a6a` | CC-BY-SA-3.0 | Pedro Hurtado (IA) |
| `thingiverse-1144960__marco_1144960.zip` | `07_breloques_etoile_star` | 2 890 784 | `cae1aa6876b288ef` | CC-BY-4.0 | marco di paolantonio (IA) |
| `thingiverse-2748477__Abstract_Star_Pendant_2748477.zip` | `07_breloques_etoile_star` | 12 209 | `2fae3adea8209740` | CC-BY-4.0 | Christophe Nys (IA) |
| `thingiverse-2573635__Double_Star_Pendant_2573635.zip` | `07_breloques_etoile_star` | 146 071 | `e9be88827c177071` | CC-BY-4.0 | Christophe Nys (IA) |
| `thingiverse-2497984__Star_Pendant_2497984.zip` | `07_breloques_etoile_star` | 214 362 | `539bb8469bcaf6b8` | CC-BY-4.0 | Christophe Nys (IA) |
| `thingiverse-194087__heart_of_the_star_jewelry_set_with_charm_194087.zip` | `07_breloques_etoile_star` | 153 629 | `238c97d29fd67b08` | CC-BY-SA-3.0 | Rachel Lawson (IA) |
| `thingiverse-1126964__Tetra_Beads_1126964.zip` | `08_perles_beads` | 17 153 415 | `1b9e834f730f463f` | CC-BY-4.0 | Fred Bartels (IA) |
| `thingiverse-2347931__Pearl_gemstone_Steven_Universe_2347931.zip` | `08_perles_beads` | 257 987 | `08bd44f46db58ff4` | CC-BY-4.0 | Irene Serrano Diego (IA) |

*(SHA-256 complets dans les logs individuels `SOURCES.txt`, `LOG_BAGUES.md` et `LOG_CHAINES.md`.)*

---

## 5. Fichiers rejetés, faux positifs & sites bloqués / ignorés

### Fichiers rejetés ou écartés (aucun fichier corrompu conservé)
- `refs-images` — **4 faux positifs retirés** après contrôle visuel/titre :
  - `ov_euro_5d7611_Pair_of_girl's_red_patent_leather_sandals;_Spain,.jpg` (sandales cuir, pas un bijou)
  - `cma_130611_Nude_Female_Dancers_from_a_Tunic.jpg` (hors sujet)
  - `cma_146107_Face_Mask_(Tehe_gla).jpg` (hors sujet)
  - `cma_456940_Ceremonial_beadwork_for_a_Xhosa_royal_woman_headdress.jpg` (hors sujet)
- `models-rings` — **1 archive sans modèle exploitable** :
  - `thingiverse-2748244` (`15_voronoi_simple_ring`) : `no_model`
- `models-anklets` — **18 items NC/ND exclus** par filtre de licence + `thingiverse-2490032` (cuff verrouillable BSD) + `EricRorich/ParametricChainSprocketGenerator` (chaîne moto/vélo).

### Sites bloqués / limités / ignorés (zéro contournement anti-bot)
- **HTTP 429 (arrêt immédiat)** : `commons.wikimedia.org` (`refs-images` et `models-rings`), `api.openverse.org` (après 14 téléchargements réussis).
- **HTTP 403 (arrêt immédiat)** : `live.staticflickr.com`, `api.artic.edu`, `api.github.com` (rate limit après 7 requêtes de `models-anklets`).
- **HTTP 410 Gone** : `collectionapi.metmuseum.org` (images CC0 du Met récupérées via Openverse).
- **Timeout** : `api.smk.dk` (15 s), `3d-api.si.edu`.
- **Ignorés volontairement (non tentés)** : BlendSwap (login), CGTrader (HTTP 202 anti-bot), Cults3D (403), Free3D (403), TurboSquid (éditorial).

---

## 6. Recommandations pour la suite Blender 5.3

1. **Décimation & retopologie avant export jeu** : les `.stl` issus d'impression 3D sont très denses et sans UV (`STL-Wedding_Gold_Ring_KTWR05_by_KTkaRAJ.stl` = 330 856 tris, `R00150.stl` = 136 246 tris, solitaires 90k–124k tris). Pour le temps réel GTA VI, viser une retopologie / `Decimate` légère (ex. 500–2 500 tris par bague d'orteil, ~1 500–6 000 tris pour une chevillère complète) puis dépliage UV + matériaux PBR or/argent/diamant.
2. **Bases prioritaires recommandées** :
   - *Bagues d'orteil* : `06_spiral_ring/spiral_ring.stl`, `07_entangled_double_spiral_ring/ring2.stl`, `04_twist_ring_pd/twist_ring_half.stl`, `09_double_ring/double_ring.stl` et `08_double_ring_stones/` (pierres séparées !). Remettre à l'échelle pour un diamètre interne ~12–18 mm (gros/2e/3e orteil).
   - *Chaînes & maillons* : utiliser un maillon léger (`thingiverse-1007865` CC0 ou `thingiverse-2170083` CC-BY-4.0) en `Array` + `Curve` autour de la cheville de Lucia, et éventuellement tester les scripts Python de `chainsmith` **après lecture manuelle du code source** (ne pas ouvrir `chainsmith.blend` aveuglément).
   - *Breloques* : `thingiverse-2666153` (cœur), `thingiverse-2748477` / `thingiverse-2497984` (étoile), `thingiverse-2347931` (perle).
3. **Attribution licences** : conserver `SOURCES.txt` et les `LICENSE_INFO.txt` pour tout asset `CC-BY` / `CC-BY-SA` / `GPL-3.0` utilisé ou adapté, et documenter les dérivés `CC-BY-SA` / `GPL` avant toute distribution publique du mod.
