--!nocheck
-- Made by outils/catalogue.py from donnees/catalogue.json. Do not edit by hand.
local Catalog = {}
Catalog.items = {
    toe = {
        { id = "nu", piece = "70DAE552", fr = "Nu au réveil", en = "Bare Morning", say_fr = "Naturel, offert, sans défense.", say_en = "Natural, offered, defenceless.", rgb = { 0.851, 0.655, 0.604 } },
        { id = "adoration", piece = "FE41A91E", fr = "Rouge Adoration", en = "Worship Red", say_fr = "Le classique qui fait baisser les yeux.", say_en = "The classic that makes eyes drop.", rgb = { 0.702, 0.078, 0.118 } },
        { id = "brique", piece = "312DF4E4", fr = "Brique Brûlante", en = "Burning Brick", say_fr = "Chaud comme le trottoir de Vice City.", say_en = "Hot as a Vice City pavement.", rgb = { 0.627, 0.157, 0.141 } },
        { id = "timide", piece = "667F46A8", fr = "Rose Timide", en = "Shy Rose", say_fr = "Il rougit quand on le regarde.", say_en = "Blushes when you stare.", rgb = { 0.698, 0.333, 0.388 } },
        { id = "or", piece = "3FB391E1", fr = "Or Fétiche", en = "Fetish Gold", say_fr = "Un trésor, au ras du sol.", say_en = "Treasure, right at floor level.", rgb = { 0.722, 0.592, 0.353 } },
        { id = "sable", piece = "C5853363", fr = "Sable Chaud", en = "Warm Sand", say_fr = "Une journée de plage, sans les sandales.", say_en = "A beach day, sandals off.", rgb = { 0.765, 0.576, 0.518 } },
        { id = "draps", piece = "299E5342", fr = "Blanc Draps Froissés", en = "Crumpled Sheets", say_fr = "Net, frais, pas très sage.", say_en = "Clean, crisp, not that innocent.", rgb = { 0.937, 0.925, 0.902 } },
        { id = "lune", piece = "7364C788", fr = "Blanc de Lune", en = "Moonlit White", say_fr = "Il se voit dans le noir. Vous aussi.", say_en = "Shows in the dark. So do you.", rgb = { 0.867, 0.886, 0.910 } },
        { id = "latex", piece = "87DC3486", fr = "Noir Latex", en = "Latex Black", say_fr = "Brillant. Autoritaire. À genoux.", say_en = "Glossy. Bossy. On your knees.", rgb = { 0.078, 0.078, 0.086 } },
        { id = "minuit", piece = "9978F936", fr = "Noir Minuit", en = "Midnight", say_fr = "L'heure où l'on enlève ses chaussures.", say_en = "The hour when shoes come off.", rgb = { 0.110, 0.114, 0.141 } },
        { id = "velours", piece = "3CAEDF7A", fr = "Noir Velours", en = "Velvet Black", say_fr = "Doux à l'œil. Pour commencer.", say_en = "Soft on the eye. For a start.", rgb = { 0.133, 0.110, 0.133 } },
        { id = "encre", piece = "AA97ECE9", fr = "Noir d'Encre", en = "Ink Black", say_fr = "La signature au bas du contrat.", say_en = "The signature at the foot of the deal.", rgb = { 0.063, 0.075, 0.102 } },
        { id = "glacon", piece = "81C0AF96", source = { "ie_rager_f_00", "D65E6919" }, fr = "Glaçon", en = "Ice Cube", say_fr = "Froid au regard. Pas au toucher.", say_en = "Cold to the eye. Not to the touch.", rgb = { 0.863, 0.910, 0.918 } },
        { id = "bonbon", piece = "BCF308C3", source = { "ag_beu_player02_f_00", "8032EC2C" }, fr = "Rose Bonbon", en = "Candy Pink", say_fr = "À déguster des yeux. Pour l'instant.", say_en = "Look, then ask nicely.", rgb = { 0.871, 0.361, 0.714 } },
        { id = "framboise", piece = "59CCBEC6", source = { "ie_atmfc_f_00", "63281B09" }, fr = "Framboise Écrasée", en = "Crushed Raspberry", say_fr = "Vingt petites taches de fruit. Enfin, dix.", say_en = "Ten ripe little berries.", rgb = { 0.710, 0.102, 0.349 } },
        { id = "cerise", piece = "418C4D84", source = { "ie_atmfc_f_00", "63281B09" }, fr = "Cerise sur l'Orteil", en = "Cherry on Toe", say_fr = "La dernière chose à regarder. La première, en fait.", say_en = "Saved for last. Noticed first.", rgb = { 0.702, 0.067, 0.122 } },
        { id = "soupir", piece = "8E8B7F92", source = { "ie_beinf_f_00", "FCF1E305" }, fr = "Rose Soupir", en = "Pink Sigh", say_fr = "Le bruit que l'on fait en le voyant.", say_en = "The sound you make when you see it.", rgb = { 0.824, 0.420, 0.651 } },
        { id = "interdit", piece = "F857E960", source = { "ie_bkglf_f_00", "7CF5B63F" }, fr = "Fuchsia Interdit", en = "Forbidden Fuchsia", say_fr = "Trop voyant pour être honnête.", say_en = "Too loud to be innocent.", rgb = { 0.749, 0.059, 0.600 } },
        { id = "braise", piece = "A5799AF3", source = { "ie_bkglf_f_00", "7CF5B63F" }, fr = "Orange Braise", en = "Ember Orange", say_fr = "Elle marche sur le feu. Vous brûlez.", say_en = "She walks on fire. You burn.", rgb = { 0.788, 0.278, 0.110 } },
        { id = "aveu", piece = "3817D577", source = { "ie_nkdjn_f_00", "44879BD2" }, fr = "Rose Aveu", en = "Pink Confession", say_fr = "Dites-le : vous avez regardé.", say_en = "Say it: you looked.", rgb = { 0.753, 0.212, 0.439 } },
    },
    ank = {
        { id = "maille", piece = "F0870703", source = { "ag_beu_f_00", "D0EE8BBA", "E86976E4", "9CB066A2", "92831675", "813BAFB9", "7FA83A36", "6A6A8217", "4F0ACB5C", "44EEE219", "3E8215B9", "23292B55" }, fr = "Laisse Légère", en = "Light Leash", say_fr = "Une chaîne fine. Qui tient l'autre bout ?", say_en = "A fine chain. Who holds the other end?", rgb = { 0.788, 0.800, 0.827 } },
        { id = "coeur", piece = "9ECA30EE", source = { "ag_beu_f_00", "D0EE8BBA", "E86976E4", "9CB066A2", "92831675", "813BAFB9", "7FA83A36", "6A6A8217", "4F0ACB5C", "44EEE219", "3E8215B9", "23292B55" }, fr = "Cœur à la Cheville", en = "Heart at the Ankle", say_fr = "Il bat à chaque pas.", say_en = "It beats with every step.", rgb = { 0.843, 0.851, 0.871 } },
        { id = "double", piece = "D8BC44BF", source = { "ie_bkglf_f_00", "7CF5B63F" }, fr = "Double Tour", en = "Twice Around", say_fr = "Un tour pour elle. Un tour pour vous.", say_en = "Once for her. Once for you.", rgb = { 0.749, 0.765, 0.800 } },
        { id = "nuit", piece = "C02A377B", source = { "ie_emmob_f_00", "85056DCF" }, fr = "Chaîne de Nuit", en = "Night Chain", say_fr = "On l'entend avant de la voir.", say_en = "You hear it before you see it.", rgb = { 0.227, 0.227, 0.251 } },
        { id = "secret", piece = "B1452070", source = { "cs_monalisa", "31979DC0" }, fr = "Chaîne Secrète", en = "Secret Chain", say_fr = "Sous le pantalon. Vous seul savez.", say_en = "Under the trousers. Only you know.", rgb = { 0.290, 0.231, 0.204 } },
        { id = "menottes", piece = "02BB8067", source = { "cs_monalisa", "31979DC0" }, fr = "Bracelets Cloutés", en = "Studded Cuffs", say_fr = "Un à chaque cheville. C'est elle qui commande.", say_en = "One on each ankle. She gives the orders.", rgb = { 0.090, 0.090, 0.102 } },
    },
    ring = {
        { id = "promesse", poses = { "L2" }, fr = "La Promesse", en = "The Promise", say_fr = "Une bague au deuxième orteil. Un pied suffit.", say_en = "One ring on the second toe. One foot is enough.", rgb = { 0.788, 0.800, 0.827 } },
        { id = "alliance", poses = { "L2", "R2" }, fr = "L'Alliance", en = "The Vow", say_fr = "Deuxième orteil, chaque pied. Comme à Jaipur.", say_en = "Second toe, each foot. As in Jaipur.", rgb = { 0.788, 0.800, 0.827 } },
        { id = "caprice", poses = { "L3" }, fr = "Le Caprice", en = "The Whim", say_fr = "Troisième orteil. Pour ceux qui savent.", say_en = "Third toe. For those who know.", rgb = { 0.788, 0.800, 0.827 } },
        { id = "souveraine", poses = { "L1" }, fr = "La Souveraine", en = "The Sovereign", say_fr = "Un gros anneau sur le gros orteil. Inclinez-vous.", say_en = "A big ring on the big toe. Bow.", rgb = { 0.788, 0.800, 0.827 } },
        { id = "couronnes", poses = { "L1", "R1" }, fr = "Les Couronnes", en = "The Crowns", say_fr = "Deux reines. Aucun roi.", say_en = "Two queens. No king.", rgb = { 0.788, 0.800, 0.827 } },
        { id = "duo", poses = { "L1", "L2" }, fr = "Le Duo", en = "The Duet", say_fr = "Le grand et la petite, côte à côte.", say_en = "Big and small, side by side.", rgb = { 0.788, 0.800, 0.827 } },
        { id = "trio", poses = { "L1", "L2", "L3" }, fr = "Le Trio", en = "The Trio", say_fr = "Trois anneaux sur un pied. Comptez encore.", say_en = "Three rings on one foot. Count again.", rgb = { 0.788, 0.800, 0.827 } },
        { id = "tresor", poses = { "L1", "L2", "L3", "R1", "R2", "R3" }, fr = "Le Trésor", en = "The Hoard", say_fr = "Six anneaux. Pas une seconde de regret.", say_en = "Six rings. Not one second of regret.", rgb = { 0.788, 0.800, 0.827 } },
    },
    hand = {
        { id = "etoile", piece = "AE72DC3B", fr = "Étoile d'Or", en = "Gold Star", say_fr = "Bonne élève. Très mauvaise influence.", say_en = "Good student. Very bad influence.", rgb = { 0.878, 0.627, 0.431 }, tip = { 0.949, 0.784, 0.294 } },
        { id = "nuage", piece = "28B99765", fr = "Septième Ciel", en = "Seventh Heaven", say_fr = "Nacre, nuages, et la suite.", say_en = "Pearl, clouds, and what follows.", rgb = { 0.788, 0.557, 0.525 }, tip = { 0.561, 0.627, 0.784 } },
        { id = "carmin", piece = "B530357C", fr = "Rouge Carmin", en = "Carmine", say_fr = "Assorti aux orteils. Forcément.", say_en = "Matches her toes. Obviously.", rgb = { 0.639, 0.086, 0.129 } },
        { id = "stiletto", piece = "FB12B332", fr = "Stiletto Rouge", en = "Red Stiletto", say_fr = "Long, pointu, sans excuses.", say_en = "Long, sharp, unapologetic.", rgb = { 0.627, 0.051, 0.106 } },
        { id = "felin", piece = "97332679", fr = "Félin et Roses", en = "Feline Roses", say_fr = "Elle ronronne. Parfois elle griffe.", say_en = "She purrs. Sometimes she claws.", rgb = { 0.753, 0.545, 0.310 }, tip = { 0.557, 0.122, 0.169 } },
        { id = "rose_noire", piece = "7F418A51", fr = "Rose Noire", en = "Black Rose", say_fr = "Offerte sans carte. Vous savez.", say_en = "Sent without a card. You know.", rgb = { 0.290, 0.063, 0.094 } },
        { id = "panthere", piece = "E6584A62", fr = "Panthère", en = "Panther", say_fr = "Noire, avec un seul doigt tacheté.", say_en = "Black, with one spotted finger.", rgb = { 0.078, 0.078, 0.086 }, tip = { 0.663, 0.502, 0.290 } },
        { id = "tigre", piece = "8D04F557", fr = "French Tigre", en = "Tiger French", say_fr = "Sage en haut. Sauvage au bout.", say_en = "Tame at the top. Wild at the tip.", rgb = { 0.851, 0.627, 0.467 }, tip = { 0.831, 0.412, 0.118 } },
        { id = "prune", piece = "027B4B39", fr = "Prune Mate", en = "Matte Plum", say_fr = "Mûre à point.", say_en = "Perfectly ripe.", rgb = { 0.271, 0.216, 0.314 } },
        { id = "gothique", piece = "F0C2ACD9", fr = "Lettres Gothiques", en = "Gothic Letters", say_fr = "Un mot par doigt. Le vôtre peut-être.", say_en = "A letter each. Maybe yours.", rgb = { 0.867, 0.627, 0.541 }, tip = { 0.090, 0.090, 0.102 } },
        { id = "sherif", piece = "8FFBF352", fr = "Étoiles Bordeaux", en = "Burgundy Stars", say_fr = "Arrêtez-moi.", say_en = "Arrest me.", rgb = { 0.725, 0.541, 0.486 }, tip = { 0.353, 0.078, 0.125 } },
        { id = "dentelle", piece = "EE9BFB75", fr = "Dentelle", en = "Lace", say_fr = "Ce qu'elle montre. Ce qu'elle cache.", say_en = "What it shows. What it hides.", rgb = { 0.718, 0.604, 0.514 }, tip = { 0.102, 0.090, 0.094 } },
        { id = "crane", piece = "5AB17B54", fr = "Memento", en = "Memento", say_fr = "Un petit crâne. Pour rester sérieux.", say_en = "A tiny skull. To stay serious.", rgb = { 0.659, 0.525, 0.447 }, tip = { 0.357, 0.275, 0.251 } },
        { id = "damier", piece = "BFDEFD70", fr = "Damier", en = "Checkers", say_fr = "À vous de jouer.", say_en = "Your move.", rgb = { 0.827, 0.635, 0.486 }, tip = { 0.090, 0.090, 0.102 } },
        { id = "citron", piece = "90C2CD84", fr = "Citron Pressé", en = "Squeezed Lemon", say_fr = "Acide. On en redemande.", say_en = "Sour. You'll want more.", rgb = { 0.918, 0.859, 0.322 } },
        { id = "peche", piece = "AB404A14", fr = "Pêche", en = "Peach", say_fr = "Douce, et un peu de duvet.", say_en = "Soft, with a little fuzz.", rgb = { 0.890, 0.627, 0.588 } },
        { id = "eventail", piece = "131916E3", fr = "Éventails", en = "Fans", say_fr = "Pour les soirées trop chaudes.", say_en = "For nights that get too warm.", rgb = { 0.827, 0.627, 0.537 }, tip = { 0.353, 0.275, 0.188 } },
        { id = "chrome", piece = "85F70AC1", fr = "Chrome Noir", en = "Black Chrome", say_fr = "Votre reflet, à ses pieds.", say_en = "Your reflection, at her feet.", rgb = { 0.298, 0.298, 0.314 } },
        { id = "clous", piece = "6C4B9D76", fr = "Clous et Nude", en = "Studs and Nude", say_fr = "Doux dessous, dur dessus.", say_en = "Soft below, hard above.", rgb = { 0.765, 0.604, 0.525 }, tip = { 0.369, 0.369, 0.388 } },
        { id = "rosee", piece = "163987C2", fr = "Chrome Rosé", en = "Rosé Chrome", say_fr = "À servir frais.", say_en = "Serve chilled.", rgb = { 0.788, 0.561, 0.494 } },
        { id = "lait", piece = "E232732E", fr = "Lait Chaud", en = "Warm Milk", say_fr = "Avant de dormir. Ou pas.", say_en = "Before bed. Or not.", rgb = { 0.941, 0.875, 0.804 } },
        { id = "croco", piece = "8FEE824D", fr = "Croco Nacré", en = "Pearl Croc", say_fr = "Elle mord en douceur.", say_en = "A gentle bite.", rgb = { 0.851, 0.765, 0.651 }, tip = { 0.776, 0.718, 0.816 } },
        { id = "orange", piece = "68BD935D", fr = "Orange Sanguine", en = "Blood Orange", say_fr = "Vif, juteux, dangereux.", say_en = "Bright, juicy, dangerous.", rgb = { 0.839, 0.282, 0.122 } },
        { id = "python", piece = "7CACD44C", fr = "Python", en = "Python", say_fr = "Il serre. Lentement.", say_en = "It squeezes. Slowly.", rgb = { 0.549, 0.482, 0.400 }, tip = { 0.110, 0.102, 0.094 } },
        { id = "crepuscule", piece = "C61BEEA7", fr = "Crépuscule", en = "Twilight", say_fr = "Bleu, violet, et plus si affinités.", say_en = "Blue, violet, and maybe more.", rgb = { 0.424, 0.455, 0.788 }, tip = { 0.659, 0.420, 0.769 } },
        { id = "lunes", piece = "2AFBB0EB", fr = "Nuit de Lunes", en = "Moon Night", say_fr = "Croissants et paillettes.", say_en = "Crescents and glitter.", rgb = { 0.914, 0.875, 0.812 }, tip = { 0.290, 0.275, 0.408 } },
        { id = "pomme", piece = "08C5CE09", fr = "Pomme Défendue", en = "Forbidden Apple", say_fr = "Croquez.", say_en = "Bite.", rgb = { 0.455, 0.761, 0.392 } },
        { id = "ardoise", piece = "694F0FC3", fr = "Ardoise", en = "Slate", say_fr = "Effacez tout. Recommencez.", say_en = "Wipe it clean. Start again.", rgb = { 0.420, 0.396, 0.376 } },
        { id = "flammes", piece = "B8CBE226", fr = "Flammes", en = "Flames", say_fr = "Ne jouez pas avec. Enfin, si.", say_en = "Don't play with it. Well, do.", rgb = { 0.788, 0.525, 0.345 }, tip = { 0.090, 0.071, 0.059 } },
        { id = "coeurs", piece = "30A99802", fr = "Petits Cœurs", en = "Little Hearts", say_fr = "Elle en a pour vous.", say_en = "She has some for you.", rgb = { 0.812, 0.635, 0.651 }, tip = { 0.416, 0.102, 0.173 } },
        { id = "baiser", piece = "5DABFB45", fr = "French Baiser", en = "French Kiss", say_fr = "Un cœur au bout de chaque doigt.", say_en = "A heart on every fingertip.", rgb = { 0.827, 0.627, 0.576 }, tip = { 0.478, 0.071, 0.188 } },
        { id = "bandedessinee", piece = "36F433DA", fr = "Bonbons Acides", en = "Sour Candy", say_fr = "Cinq doigts, cinq bêtises.", say_en = "Five fingers, five bad ideas.", rgb = { 0.843, 0.608, 0.498 }, tip = { 0.839, 0.200, 0.541 } },
        { id = "fil", piece = "939B5B9D", fr = "Fils d'Argent", en = "Silver Threads", say_fr = "Une toile. Vous êtes dedans.", say_en = "A web. You're in it.", rgb = { 0.780, 0.604, 0.494 }, tip = { 0.835, 0.843, 0.863 } },
        { id = "craie", piece = "D5553650", fr = "Blanc Craie", en = "Chalk White", say_fr = "Pour écrire son nom au tableau.", say_en = "To write her name on the board.", rgb = { 0.922, 0.851, 0.827 } },
    },
    shoe = {},
}
Catalog.looks = {
    { id = "culte", fr = "Culte du Pied", en = "Foot Cult", say_fr = "Rouge, chaîne, genoux.", say_en = "Red, chain, knees.", toe = "adoration", ank = "maille", hand = "carmin", ring = "promesse" },
    { id = "donjon", fr = "Maîtresse de Maison", en = "Lady of the House", say_fr = "Noir latex et clous. Demandez la permission.", say_en = "Latex black and studs. Ask permission.", toe = "latex", ank = "menottes", hand = "chrome", ring = "couronnes" },
    { id = "mariee", fr = "La Mariée Pieds Nus", en = "The Barefoot Bride", say_fr = "Blanc, argent, et deux alliances.", say_en = "White, silver, and two vows.", toe = "draps", ank = "coeur", hand = "lait", ring = "alliance" },
    { id = "plage", fr = "Vice Beach", en = "Vice Beach", say_fr = "Orange braise et sable partout.", say_en = "Ember orange and sand everywhere.", toe = "braise", ank = "double", hand = "orange", ring = "caprice" },
    { id = "bonbon", fr = "Boutique de Bonbons", en = "Candy Shop", say_fr = "Rose partout. On ne touche pas la vitrine.", say_en = "Pink all over. Don't touch the glass.", toe = "bonbon", ank = "coeur", hand = "bandedessinee", ring = "none" },
    { id = "neon", fr = "Néon Fuchsia", en = "Fuchsia Neon", say_fr = "Pour danser jusqu'à perdre ses chaussures.", say_en = "For dancing until the shoes are lost.", toe = "interdit", ank = "nuit", hand = "crepuscule", ring = "duo" },
    { id = "sage", fr = "Presque Sage", en = "Almost Good", say_fr = "Nu, discret, coupable quand même.", say_en = "Nude, discreet, guilty anyway.", toe = "nu", ank = "maille", hand = "peche", ring = "none" },
    { id = "fauve", fr = "Fauve", en = "Wildcat", say_fr = "Or au pied, griffes tigrées.", say_en = "Gold below, tiger claws above.", toe = "or", ank = "secret", hand = "tigre", ring = "souveraine" },
    { id = "glace", fr = "Reine des Glaces", en = "Ice Queen", say_fr = "Froide. Demandez-lui de vous réchauffer.", say_en = "Cold. Ask her to warm you up.", toe = "glacon", ank = "double", hand = "craie", ring = "trio" },
    { id = "fraise", fr = "Fraise Écrasée", en = "Crushed Berries", say_fr = "Framboise aux orteils, cœurs aux doigts.", say_en = "Raspberry toes, hearts on her fingers.", toe = "framboise", ank = "coeur", hand = "baiser", ring = "promesse" },
}

local by_id, by_piece = {}, {}
for slot, list in Catalog.items do
    by_id[slot], by_piece[slot] = {}, {}
    for _, it in list do by_id[slot][it.id] = it; if it.piece then by_piece[slot][it.piece] = it.id end end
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
