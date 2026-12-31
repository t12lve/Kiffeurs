--!nocheck
-- Everything the player reads, in French and English.
local Words = { lang = "fr" }
local W = {
    tab_toe = { "Vernis", "Polish" }, tab_nail = { "Ongles", "Nails" }, tab_ank = { "Cheville", "Ankle" }, tab_ring = { "Bagues", "Rings" }, tab_hand = { "Mains", "Hands" },
    tab_skin = { "Pieds", "Feet" }, tab_look = { "Looks", "Looks" }, tab_room = { "Boudoir", "Boudoir" }, tab_set = { "Réglages", "Settings" },
    skin_own = { "Peau naturelle", "Natural skin" }, say_skin_own = { "Le jeu décide. Rien n'est forcé.", "The game decides. Nothing forced." },
    skin_clean = { "Pieds propres", "Clean feet" }, say_skin_clean = { "Lavés à l'instant. Frais et nets.", "Freshly washed. Clean and soft." },
    skin_glow = { "Peau satinée", "Satin glow" }, say_skin_glow = { "Propres, avec un voile doré de lotion.", "Clean, with a warm lotion sheen." },
    skin_damp = { "Pieds humides", "Damp feet" }, say_skin_damp = { "Au sortir de l'eau ou du bord de mer.", "Fresh from the water or shoreline." },
    skin_dust = { "Légèrement sales", "Lightly dusty" }, say_skin_dust = { "Quelques pas dehors, sans sandales.", "A few steps outside, sandals off." },
    skin_dirty = { "Pieds sales", "Dirty feet" }, say_skin_dirty = { "Une longue balade pieds nus à Vice City.", "A long barefoot walk through Vice City." },
    skin_filthy = { "Très sales", "Very dirty" }, say_skin_filthy = { "Marqués par la rue. Sans filtre.", "Marked by the street. Unfiltered." },
    skin_pack = { "Détail HD actif", "Active HD detail" },
    say_skin_pack = { "Textures .dgtex (vise-textures.asi). Changez de pack via l'app Kiffeurs.", ".dgtex textures (vise-textures.asi). Switch packs in the Kiffeurs app." },
    pack_stock = { "Jeu d'origine", "Stock game" },
    pack_clean = { "Studio Propre", "Clean Studio" },
    pack_deep = { "Ultra Détail", "Ultra Detail" },
    pack_sand = { "Plage Sablée", "Sandy Beach" },
    pack_dirty = { "Pieds Sales", "Dirty Soles" },
    own = { "Comme avant", "As before" }, none = { "Cheville nue", "Bare ankle" },
    own_say = { "Ce qu'elle portait avant vous.", "What she wore before you." },
    none_say = { "Rien. C'est déjà beaucoup.", "Nothing. That's already a lot." },
    bare = { "Sans bague", "No ring" }, bare_say = { "Dix orteils libres.", "Ten free toes." },
    idle = { "PRÊTE", "READY" }, working = { "ELLE SE PRÉPARE", "GETTING READY" }, waiting = { "PATIENCE", "BE PATIENT" },
    jason = { "Lucia seulement. Jason garde ses chaussettes.", "Lucia only. Jason keeps his socks on." },
    busy = { "Pas maintenant. Elle est occupée.", "Not now. She's busy." },
    car = { "Pas en voiture. Laissez-la descendre.", "Not in the car. Let her step out." },
    absent = { "Lucia n'est pas encore là.", "Lucia isn't here yet." },
    monitor = { "Le bracelet du tribunal reste. Le reste est à vous.", "The court's monitor stays. The rest is yours." },
    nail_paused = { "Ongles 3D en pause (chaussures fermées).", "3D nails paused (closed shoes)." },
    missing = { "Cette pièce n'est pas disponible ici.", "That piece isn't available here." },
    slow = { "Le jeu n'a pas chargé la pièce. Réessayez.", "The game didn't load the piece. Try again." },
    refused = { "Le jeu a refusé. Rien n'a changé.", "The game refused. Nothing changed." },
    unreadable = { "Lucia n'est pas lisible pour l'instant.", "Can't read Lucia right now." },
    room_view = { "Regarder de près", "Look closer" }, room_bare = { "Pieds nus", "Barefoot" },
    room_wiggle = { "Taper du pied", "Tap her foot" }, room_surprise = { "Surprenez-moi", "Surprise me" },
    room_all = { "Tout comme avant", "All as before" },
    room_zoom = { "Zoom", "Zoom" }, say_zoom = { "Plus près. Encore.", "Closer. And closer." },
    room_lamp = { "Lampe douce", "Soft lamp" }, say_lamp = { "Pour la vue de près. Elle a l'air dorée.", "For the close view. It turns her golden." },
    say_view = { "Six angles, au ras du sol.", "Six angles, down at floor level." },
    say_bare = { "Les chaussures restent à l'entrée.", "Shoes stay at the door." },
    say_wiggle = { "Elle s'impatiente. Vous regardez encore.", "She's getting impatient. You're still looking." },
    say_surprise = { "Fermez les yeux. Ouvrez-les plus bas.", "Close your eyes. Open them lower." },
    say_all = { "On se rhabille. Rien n'a existé.", "Dress up. None of this happened." },
    set_auto = { "Remettre après un changement", "Put back after a change" },
    say_auto = { "Nouvelle tenue, même obsession.", "New outfit, same obsession." },
    set_lang = { "Langue", "Language" }, lang = { "Français", "English" }, say_lang = { "French or English.", "Français ou anglais." },
    set_key = { "Touche du tiroir", "Drawer key" }, say_key = { "Manette : LB + flèche bas.", "Pad: LB + D-pad down." },
    on = { "Oui", "Yes" }, off = { "Non", "No" },
    v_off = { "Vue du jeu", "Game view" }, v_close = { "De près", "Close" }, v_top = { "D'en haut", "From above" },
    v_left = { "Profil gauche", "Left side" }, v_right = { "Profil droit", "Right side" },
    v_floor = { "Au ras du sol", "Floor level" }, v_back = { "Talons", "Heels" },
    v_hand = { "Main droite", "Right hand" }, v_fingers = { "Main gauche", "Left hand" },
    h_pick = { "Choisir", "Pick" }, h_view = { "Angle", "Angle" }, h_love = { "Coup de cœur", "Favourite" },
    h_tab = { "Rubrique", "Section" }, h_close = { "Fermer", "Close" },
    look_keep = { "Garder ce look", "Keep this look" }, say_keep = { "Pour y revenir. On y revient toujours.", "To come back to. One always does." },
    empty = { "Rien ici pour l'instant.", "Nothing here yet." },
    hello = { "Kiffeurs est là. %s pour ouvrir.", "Kiffeurs is here. %s to open." },
}
function Words.get(key)
    local w = W[key]
    return if w then w[if Words.lang == "en" then 2 else 1] else key
end
function Words.of(item, field) -- "" for the name, "say" for the line under it
    return if field == "say" then item["say_" .. Words.lang] or "" else item[Words.lang] or item.id
end
function Words.known(key) return W[key] ~= nil end
Words.all = W
return Words
