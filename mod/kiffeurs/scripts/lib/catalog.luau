--!nocheck
-- Made by outils/catalogue.py from donnees/catalogue.json. Do not edit by hand.
local Catalog = {}
Catalog.items = {
    toe = {
        { id = "nu", piece = "70DAE552", fr = "Nu au réveil", en = "Bare Morning", say_fr = "Naturel, offert, sans défense.", say_en = "Natural, offered, defenceless.", rgb = { 0.851, 0.655, 0.604 } },
        { id = "adoration", piece = "FE41A91E", fr = "Rouge Adoration", en = "Worship Red", say_fr = "Le classique qui fait baisser les yeux.", say_en = "The classic that makes eyes drop.", rgb = { 0.702, 0.078, 0.118 } },
        { id = "brique", piece = "312DF4E4", fr = "Brique Brûlante", en = "Burning Brick", say_fr = "Chaud comme le trottoir de Vice City.", say_en = "Hot as a Vice City pavement.", rgb = { 0.557, 0.184, 0.133 } },
        { id = "timide", piece = "667F46A8", fr = "Rose Timide", en = "Shy Rose", say_fr = "Il rougit quand on le regarde.", say_en = "Blushes when you stare.", rgb = { 0.725, 0.447, 0.486 } },
        { id = "or", piece = "3FB391E1", fr = "Or Fétiche", en = "Fetish Gold", say_fr = "Un trésor, au ras du sol.", say_en = "Treasure, right at floor level.", rgb = { 0.769, 0.604, 0.235 } },
        { id = "sable", piece = "C5853363", fr = "Sable Chaud", en = "Warm Sand", say_fr = "Une journée de plage, sans les sandales.", say_en = "A beach day, sandals off.", rgb = { 0.804, 0.690, 0.584 } },
        { id = "draps", piece = "299E5342", fr = "Blanc Draps Froissés", en = "Crumpled Sheets", say_fr = "Net, frais, pas très sage.", say_en = "Clean, crisp, not that innocent.", rgb = { 0.937, 0.925, 0.902 } },
        { id = "lune", piece = "7364C788", fr = "Blanc de Lune", en = "Moonlit White", say_fr = "Il se voit dans le noir. Vous aussi.", say_en = "Shows in the dark. So do you.", rgb = { 0.867, 0.886, 0.910 } },
        { id = "latex", piece = "87DC3486", fr = "Noir Latex", en = "Latex Black", say_fr = "Brillant. Autoritaire. À genoux.", say_en = "Glossy. Bossy. On your knees.", rgb = { 0.078, 0.078, 0.086 } },
        { id = "minuit", piece = "9978F936", fr = "Noir Minuit", en = "Midnight", say_fr = "L'heure où l'on enlève ses chaussures.", say_en = "The hour when shoes come off.", rgb = { 0.110, 0.114, 0.141 } },
        { id = "velours", piece = "3CAEDF7A", fr = "Noir Velours", en = "Velvet Black", say_fr = "Doux à l'œil. Pour commencer.", say_en = "Soft on the eye. For a start.", rgb = { 0.133, 0.110, 0.133 } },
        { id = "encre", piece = "AA97ECE9", fr = "Noir d'Encre", en = "Ink Black", say_fr = "La signature au bas du contrat.", say_en = "The signature at the foot of the deal.", rgb = { 0.063, 0.075, 0.102 } },
    },
    ank = {
    },
    hand = {
    },
    shoe = {},
}
Catalog.looks = {
}

local by_id, by_piece = {}, {}
for slot, list in Catalog.items do
    by_id[slot], by_piece[slot] = {}, {}
    for _, it in list do by_id[slot][it.id] = it; by_piece[slot][it.piece] = it.id end
end
function Catalog.find(slot, id) return by_id[slot] and by_id[slot][id] end
-- the id of the first of our pieces in "0x<variant><piece>,..."
function Catalog.of_piece(slot, pieces)
    for p in string.gmatch(pieces, "[^,]+") do
        local id = by_piece[slot][string.upper(string.sub(p, 11, 18))]
        if id then return id end
    end
    return nil
end
return Catalog
