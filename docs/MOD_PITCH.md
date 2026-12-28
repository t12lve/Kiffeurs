# KiFFEURS v1.1.0 — Launch Pitches (EN + FR)
*Reddit · Discord · X / Twitter · YouTube · Mod Forums*  
*Tone: "If you know, you know / On se sait", classy, self-aware, zero kinkshame, serious engineering flex.*

- **Launch Film (YouTube):** https://youtu.be/mwYJzYPtdhc
- **Interactive 3D Website:** https://t12lve.github.io/Kiffeurs/
- **Download (GitHub Releases):** https://github.com/t12lve/Kiffeurs/releases/latest
- **Source Code:** https://github.com/t12lve/Kiffeurs

---

## 1. ONE-LINERS (Short Hooks)

### [EN]
> **"Kiffeur"** *(French slang, n.)*: literally an **Enjoyer**. **v1.1.0** adds a dedicated **Feet tab (8 tabs total)** with **4 HD `.dgtex` foot texture packs** (*Clean Studio*, *Ultra Detail*, *Sandy Beach*, *Dirty Soles*) + instant live toggles (*Barefoot*, *Clean*, *Satin*, *Wet*) on top of 29 Blender 3D jewels, 34 manicures, a floor-level Boudoir cam, a Rust/Tauri app (5 smooth 3D preview cards), 4K DLSS 5 ShutterSix capture, and zero save-file pollution. *If you know, you know.* 😉  
> ▶ Watch the 56s launch film: https://youtu.be/mwYJzYPtdhc · Download: https://github.com/t12lve/Kiffeurs/releases/latest

### [FR]
> Entre **kiffeurs**, on ne va pas se mentir : la **v1.1.0** ajoute un **8e onglet `Pieds`** avec **4 packs de textures HD `.dgtex`** (*Studio Propre*, *Ultra Détail*, *Plage Sablée*, *Pieds Sales*) et modes live instantanés (*Pieds nus*, *Propre*, *Satinée*, *Humide*), en plus des 20 vernis, **29 bijoux 3D Blender**, 34 manucures, app second écran Tauri (5 cartes d'aperçu 3D fluides), 4K DLSS 5 ShutterSix et zéro trace dans vos sauvegardes. *On se sait.* 😉  
> ▶ Film de lancement (0:56) : https://youtu.be/mwYJzYPtdhc · Télécharger : https://github.com/t12lve/Kiffeurs/releases/latest

---

## 2. LONG POST — REDDIT / DISCORD (`r/GTAVI`, `r/GTA6Mods`, VISE & ShutterSix Discords)

### [EN] — International Post

**Title:** `I built "Kiffeurs" — a luxury pedicure, manicure & 29-piece custom 3D foot-jewelry suite for Lucia (+ second-screen app & 4K DLSS 5 integration). Yes, really. Fellow enjoyers, get in here.`

Hey everyone,

First, a quick French slang lesson for our international friends: in French, ***kiffer*** means to genuinely enjoy, savour, or vibe with something without apology. A ***kiffeur*** is, quite literally, an **Enjoyer** — a connoisseur.

And look… we're all adults here. Someone was going to make a dedicated pedicure & foot-jewelry mod for Lucia eventually. The problem is that earlier attempts either hit `"No known kit"` walls, lose borrowed pieces the moment you change clothes, or worse — write weird outfit states straight into your story saves.

So instead of half-assing it, I gave it the exact same engineering treatment as **ShutterSix**. Zero judgment, zero jank, pure craftsmanship:

▶ **Launch Film (0:56):** https://youtu.be/mwYJzYPtdhc  
💎 **Spin all 29 Blender 3D Jewels live in your browser:** https://t12lve.github.io/Kiffeurs/  
⬇ **Download (`v1.1.0` Windows Installer & Portable ZIP):** https://github.com/t12lve/Kiffeurs/releases/latest

**What's New in `v1.1.0`:**
- **8th Tab — `Feet` (`Pieds`)** in both the `F11` drawer (now **8 tabs**) and `Kiffeurs.exe` (with **5 smooth 3D preview cards**).
- **4 HD `.dgtex` Foot Texture Packs** (*Clean Studio*, *Ultra Detail*, *Sandy Beach*, *Dirty Soles*) + 1-click *Vanilla* reset, targeting Lucia's 4 verified foot keys (`684784BDAAF9DD3C`, `5091E86DE6196BC3`, `9BAF566E90F2368A`, `B7A892D94937FDF0`).
- **Instant Live Skin Toggles (ALL runners):** *Barefoot* (on/off), *Clean*, *Satin Sheen* (`0.45`), *Wet Feet* (`0.90`), plus *All as before* restore. (Fixed wet skin greying by removing `_SET_PED_VISUAL_WETNESS_RANGE(-2, 2)`.)
- **Honest limits:** no 3D foot-shape mesh/morph editor; `.dgtex` packs require `vise-textures.asi` (VISE `1.2.0+` recommended) on DirectStorage/file-reading runners (Tequila Classic, LMB, Darner, Anachronic — live modes only on Tequila Native); *Wet Feet* adds a light shoulder sheen; *Dirty Soles* focuses grime underneath soles/heels.

**Everything else inside Kiffeurs (`v1.1.0`):**
- **20 Toe Polishes & 34 Matching Manicures:** Every hidden polish & nail art piece unlocked and curated with cheeky bilingual flavour text (*Worship Red*, *Fetish Gold*, *Crumpled Sheets*, *Latex Black*, *Forbidden Fuchsia*, *Red Stiletto*, *Tiger French*…).
- **29 Original 3D Jewels Sculpted in Blender:** Not textures — real `.zdr`/`.ztyp` 3D models pinned to Lucia's toe (`Toe10`, `Toe20`) and `Calf` bones that stay locked in place while walking:
  - **23 custom toe rings** (crowns, coiled serpents, three rubies, beating hearts, crescent moons, spirals, eternity bands, little bells, cages…) + 8 multi-toe combinations up to 6 rings at once.
  - **6 custom ankle chains & cuffs** (fine gold chain, dangling red heart chain, string of pearls, 7-charm anklet, 22-bell silver payal, black studded cuff) + 6 unlocked Rockstar anklets (12 total).
- **13 One-Click Signature Looks (+ Up to 8 Custom Presets):** *Foot Cult*, *Lady of the House*, *The Barefoot Bride*, *Vice Beach*, *Candy Shop*, *Fuchsia Neon*, *Boudoir*, *Jingle*… plus a *Surprise Me* button.
- **Smart Barefoot & Story Logic:** Picking a toe ring automatically slips Lucia's shoes off (no floating rings inside stilettos), while anklets leave her shoes alone. It **never** touches her story-mandated court ankle monitor, waits quietly when you're driving or playing as Jason, and `"All as before"` restores her original look down to the exact hash.
- **Boudoir Camera, Optical Zoom & Soft Lamp:** 6 floor-level foot angles + 2 hand angles, smart `×1 / ×1.5 / ×2` zoom that reframes onto a single foot so toes don't clip out of view, a warm ground-level Soft Lamp for night shots, and a *Tap her foot* toggle.
- **Second-Screen Desktop App (`Kiffeurs.exe`, Rust + Tauri 2):** Real in-game photographs for all 110 pieces on your second monitor, instant EN/FR switch, and a 1-click **Take the photo** button that talks directly to **[ShutterSix](https://github.com/t12lve/ShutterSix)** over its local pipe for **4K DLSS 5 Neural Rendering** shots (or captures cleanly standalone with zero ReShade needed).
- **Guided Windows Installer + 100% Save-Safe:** Auto-detects Tequila + VISE (`1.2.0+` recommended for `.dgtex` packs), ships an offline EN/FR HTML guide, uses zero memory patching, and makes **zero writes to GTA VI `.sav` files**. Uninstall anytime and your save loads 100% vanilla.

100% free, open-source (`GPL-3.0-or-later`), offline single-player, zero telemetry.  
For those who know — enjoy. 😉

---

### [FR] — Post Francophone

**Titre :** `J'ai créé « Kiffeurs » — la suite pédicure, manucure & 29 bijoux de pied 3D sur mesure pour Lucia (+ app compagnon & pont photo 4K DLSS 5 ShutterSix). Entre gens de goût, on se sait.`

Salut à tous,

On est entre adultes, aucun kinkshame ici : tout le monde savait qu'un vrai mod dédié aux pieds et aux mains de Lucia finirait par sortir sur GTA VI PC. Sauf qu'entre les erreurs `« No known kit »`, les pièces qui disparaissent dès qu'on change de tenue et le risque de pourrir sa sauvegarde solo, il manquait un outil fait avec le même niveau de finition que **ShutterSix**.

▶ **Film de lancement (0:56) :** https://youtu.be/mwYJzYPtdhc  
💎 **Faire tourner les 29 bijoux Blender en 3D sur le site :** https://t12lve.github.io/Kiffeurs/  
⬇ **Télécharger (`v1.1.0`, installeur Windows & ZIP portable) :** https://github.com/t12lve/Kiffeurs/releases/latest

**Nouveautés `v1.1.0` :**
- **8e onglet `Pieds`** dans le tiroir `F11` (**8 onglets**) et dans `Kiffeurs.exe` (**5 cartes d'aperçu 3D fluides**).
- **4 packs de textures HD `.dgtex`** (*Studio Propre*, *Ultra Détail*, *Plage Sablée*, *Pieds Sales*) + retour *Jeu d'origine*, sur les 4 clés vérifiées de Lucia (`684784BDAAF9DD3C`, `5091E86DE6196BC3`, `9BAF566E90F2368A`, `B7A892D94937FDF0`).
- **Bascules peau instantanées (tous lanceurs) :** *Pieds nus* (on/off), *Pieds propres*, *Peau satinée* (`0.45`), *Pieds humides* (`0.90`) et *Tout comme avant*. (`_SET_PED_VISUAL_WETNESS_RANGE(-2, 2)` retiré après tests en jeu car il grisait la peau.)
- **Limites assumées :** pas d'éditeur de forme 3D / morph sliders ; packs `.dgtex` via `vise-textures.asi` (VISE `1.2.0+` recommandé) sur lanceurs DirectStorage/lecture fichier (Tequila Classic, LMB, Darner, Anachronic — modes live uniquement sur Tequila Native) ; *Pieds humides* ajoute une légère brillance sur les épaules ; *Pieds Sales* concentre la crasse sous la plante et les talons.

**Tout le reste dans Kiffeurs (`v1.1.0`) :**
- **20 vernis d'orteils & 34 manucures assorties :** *Nu au réveil*, *Rouge Adoration*, *Or Fétiche*, *Blanc Draps Froissés*, *Noir Latex*, *Fuchsia Interdit*, *Stiletto Rouge*, *French Tigre*, *Dentelle*… chacun avec sa petite réplique complice en FR et EN.
- **29 bijoux 3D originaux façonnés dans Blender :** de vrais modèles `.zdr`/`.ztyp` attachés aux os des orteils et de la cheville qui suivent la marche sans broncher :
  - **23 bagues d'orteil sur mesure** (couronne, serpent, trois rubis, cœur battant, lune, spirale, éternité, chapelet, grelots, laurier, cage…) + 8 compositions multi-orteils jusqu'à 6 anneaux.
  - **6 chaînes & manchettes inédites** (chaîne fine or, chaîne au cœur rouge, rang de perles, breloques, payal à 22 grelots, manchette cloutée) + 6 chevillères cachées du jeu (12 au total).
- **13 Looks signatures en 1 clic (+ jusqu'à 8 looks personnels) :** *Culte du Pied*, *Maîtresse de Maison*, *La Mariée Pieds Nus*, *Vice Beach*, *Boutique de Bonbons*, *Boudoir*, *La Captive*, *Clochettes*… et un bouton *Surprenez-moi*.
- **Caméra Boudoir au ras du sol & Lampe douce :** 6 angles pieds + 2 angles mains, zoom `×1 / ×1,5 / ×2` qui vise un seul pied en gros plan pour garder les 5 orteils nets, lampe douce chaude pour déboucher les ombres la nuit, mode pieds nus en 1 clic et animation *Taper du pied*.
- **App compagnon Bureau (`Kiffeurs.exe`, Rust + Tauri 2) :** vraies photos en jeu pour les 110 pièces sur un second écran, bilingue FR/EN, et photo 4K en un clic — connectée nativement au tube de **[ShutterSix](https://github.com/t12lve/ShutterSix)** (avec **DLSS 5** à la demande), ou autonome sans lui ni ReShade.
- **Installeur Windows guidé + Zéro trace dans vos sauvegardes :** détecte automatiquement Tequila + VISE (`1.2.0+` recommandé pour `.dgtex`), ouvre un guide illustré hors-ligne, n'écrit jamais dans les fichiers `.sav` du jeu, ne touche jamais au bracelet électronique du scénario, attend sagement en voiture ou avec Jason, et remet tout seul votre look en `0,8 s` après un chargement ou l'hôpital.

Gratuit, open-source (`GPL-3.0-or-later`), 100 % hors-ligne, zéro télémétrie.  
Bon kiff à tous. 😉

---

## 3. SHORT POST — X / TWITTER / DISCORD ANNOUNCEMENT

### [EN]
```text
KiFFEURS v1.1.0 for GTA VI PC 💅✨
("Kiffeur" = French slang for "Enjoyer". If you know, you know 😉)

• NEW: 8th "Feet" tab + 4 HD .dgtex packs (Clean Studio, Ultra Detail, Sandy Beach, Dirty Soles) + live skin toggles (Barefoot, Clean, Satin, Wet)
• 20 toe polishes + 34 matching manicures + 29 Blender 3D toe rings & anklets
• Second-screen Tauri app (5 smooth 3D preview cards) + 4K DLSS 5 ShutterSix bridge
• 100% save-safe · honest limits: surface/textures only (no mesh morphs); .dgtex needs DirectStorage runner (live modes on all runners)

▶ Launch film: https://youtu.be/mwYJzYPtdhc
💎 3D showcase & before/after: https://t12lve.github.io/Kiffeurs/
⬇ Download: https://github.com/t12lve/Kiffeurs/releases/latest
```

### [FR]
```text
KiFFEURS v1.1.0 débarque sur GTA VI PC 💅✨
Entre gens de goût, on se sait 😉

• NOUVEAU : 8e onglet « Pieds » + 4 packs HD .dgtex (Studio Propre, Ultra Détail, Plage Sablée, Pieds Sales) + modes live (Pieds nus, Propre, Satinée, Humide)
• 20 vernis + 34 manucures + 29 bagues & chaînes 3D Blender
• App compagnon Tauri (5 cartes d'aperçu 3D) + pont 4K DLSS 5 ShutterSix
• Zéro trace dans vos sauvegardes · limites assumées : textures/peau uniquement (pas de morph 3D) ; .dgtex sur lanceurs DirectStorage (live sur tous)

▶ Film de lancement : https://youtu.be/mwYJzYPtdhc
💎 Vitrine 3D & avant/après : https://t12lve.github.io/Kiffeurs/
⬇ Téléchargement : https://github.com/t12lve/Kiffeurs/releases/latest
```
