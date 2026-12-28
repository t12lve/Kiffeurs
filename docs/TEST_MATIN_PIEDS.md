# Test du matin — Détails des pieds de Lucia (≤ 5 minutes)

Tout a été compilé, généré, validé hors jeu et pré-installé dans le bac à sable `runtime\native\` (`essai\data` — ta vraie sauvegarde n'est jamais touchée).

## Ce qui est déjà prêt ce matin
- **Mod Luau** (`runtime\native\packages\kiffeurs`) : nouvel onglet **Pieds / Feet** (pieds nus / avec chaussures, 7 états propreté/saleté/lotion/humides en direct, affichage du pack HD actif).
- **Textures HD `.dgtex`** (`runtime\native\mods\textures\kiffeurs_feet`) : pack **Studio Propre (`clean`)** déjà installé sur les 4 textures exactes des pieds de Lucia (`0x684784BDAAF9DD3C` albedo exclusive Lucia, `0x5091E86DE6196BC3` normale, `0x9BAF566E90F2368A` matériau/roughness/AO 1024×1024, `0xB7A892D94937FDF0` micro-détail normale BC5).
- **App Compagnon** (`companion\target\release\kiffeurs.exe`) : nouvel onglet **Pieds / Feet** avec aperçus 3D des 5 packs (`Jeu d'origine`, `Studio Propre`, `Ultra Détail`, `Plage Sablée`, `Pieds Sales`) + contrôles en direct.

---

## Plan chrono (5 minutes max)

### 0:00 – 1:00 · Contrôle rapide + lancement
1. Vérifier que tout est vert :
   ```powershell
   .\essai\verifier_pieds_matin.ps1 -Status
   ```
2. Lancer le jeu **sur la copie de test** comme d'habitude (`runtime\tequila-launcher.exe` / `essai\jouer.ps1`).

### 1:00 – 2:30 · Test en direct dans le tiroir (F11)
1. En jeu avec Lucia, appuie sur **`F11`**, va sur l'onglet **`Pieds`** (`Q` / `E`).
2. Active **`Pieds nus`** → vérifie que ses chaussures s'enlèvent et que la vue zoomée (**`Espace`** + **`Boudoir` → `Zoom x2`**) montre les nouveaux détails de peau (plis de voûte, plante rosée, coussinets, tendons, zéro couture à la cheville).
3. Teste en direct dans l'onglet **`Pieds`** (dans cet ordre pour vérifier aussi le spawn de saleté après lavage) :
   - **`Pieds propres`** (lavage complet instantané)
   - **`Légèrement sales`** → **`Pieds sales`** → **`Très sales`** → **`Légèrement sales`** (vérifie la zone `lowerzone` après lavage et le retour en douceur)
   - **`Peau satinée`** (voile satiné lotion, `0.55`) vs **`Pieds humides`** (humidité chevilles/pieds + voile `0.35`)
   - **`Pieds nus` → `Non`** (remet ses chaussures d'origine)
   - **`Tout comme avant`** (dans `Boudoir`) : tout revient à l'état d'origine.

### 2:30 – 3:30 · Vérification du log `vise-textures`
Sans fermer ou juste après avoir testé, lance :
```powershell
.\essai\verifier_pieds_matin.ps1 -CheckLog
```
Tu dois voir `[OK]` sur les 4 clés Lucia (`684784BDAAF9DD3C`, `5091E86DE6196BC3`, `9BAF566E90F2368A`, `B7A892D94937FDF0`) et `Zero erreur Luau Kiffeurs`.

### 3:30 – 5:00 · Test optionnel d'un autre pack HD + App Compagnon
1. Ouvre l'app compagnon **isolée sur le bac à sable** (sans toucher ton vrai lanceur `E:\vodkaGTA\tequila`) :
   ```powershell
   .\essai\verifier_pieds_matin.ps1 -Companion
   ```
   Puis va sur l'onglet **`Pieds`** : vérifie les boutons en direct et les 5 cartes HD.
2. Pour essayer **`Ultra Détail`** (`deep`), **`Plage Sablée`** (`sand`), **`Pieds Sales`** (`dirty`) ou comparer avec **`Jeu d'origine`** (`stock`) :
   - Clique simplement sur la carte dans l'app compagnon (ou lance `.\essai\verifier_pieds_matin.ps1 -Preset deep`), puis relance le jeu.

## Revenir au jeu 100 % stock en 1 seconde
```powershell
.\essai\verifier_pieds_matin.ps1 -Preset stock
```
(Aucun fichier du dossier du jeu `E:\vodkaGTA\gamu\game` n'a jamais été modifié.)

## Note compatibilité moteurs (vérifiée en jeu le 2026-12-28)
- **Packs HD `.dgtex` (`vise-textures.asi`)** : nécessitent un moteur qui expose DirectStorage ou lit les `.ttpf` directement (**Tequila Classic**, LMB, Darner, Anachronic). Sur **Tequila Native**, `XCRDAPI.dll!DStorageGetFactory` est actuellement stubbé (`WARN tequila_pc::system::absent`), donc les `.dgtex` ne sont pas encore injectés en Native.
- **Modes live de l'onglet `Pieds` (F11)** (`Pieds nus`, `Pieds propres`, `Peau satinée`, `Pieds humides`, `Chaussures`, `Tout comme avant`) : fonctionnent sur **tous** les moteurs, y compris Tequila Native.
- **Humidité & teinte de peau** : `PED::_SET_PED_VISUAL_WETNESS_RANGE(-2.0, 2.0)` a été retiré car il grisait la peau de Lucia ; `glow` (`0.45`) et `damp` (`0.90`) combinent `SET_PED_WETNESS_HEIGHT(-0.78)` et `_SET_PED_WETNESS_AMOUNT` (brillance réaliste sur les pieds, légère brillance résiduelle sur les épaules inhérente à la native GTA VI).
