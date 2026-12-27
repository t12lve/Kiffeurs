"""Fabrique les deux catalogues (mod et app) a partir de donnees/catalogue.json. Usage : catalogue.py [--verifier]"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
MOD, APP = R / "mod/kiffeurs/scripts/lib/catalog.luau", R / "companion/ui/data/catalogue.js"
SLOT = {"vernis": "toe", "bijoux": "ank", "mains": "hand"}

def controle(c):
    ids = {}
    for cle, slot in SLOT.items():
        vus, pieces = set(), set()
        for i in c[cle]:
            assert re.fullmatch(r"[a-z0-9_]{1,24}", i["id"]) and i["id"] not in ("own", "none"), i["id"]
            assert i["id"] not in vus and i["piece"] not in pieces, "double : " + i["id"]
            assert re.fullmatch(r"[0-9A-F]{8}", i["piece"]) and re.fullmatch(r"#[0-9A-F]{6}", i["couleur"].upper()), i["id"]
            assert i["piece"] not in ("71FA0D78", "843B3916"), "bracelet electronique"
            assert i["source"] is None or (len(i["source"]) == 2 and re.fullmatch(r"[0-9A-F]{8}", i["source"][1])), i["id"]
            for t in ("fr", "en", "mot_fr", "mot_en"): assert i[t].strip(), i["id"] + " " + t
            vus.add(i["id"]); pieces.add(i["piece"])
        ids[slot] = vus
    for l in c["looks"]:
        for slot in ("toe", "ank", "hand"):
            assert l.get(slot, "own") in ids[slot] | {"own"} | ({"none"} if slot == "ank" else set()), l["id"] + " " + slot

def luau(v):
    if v is None: return "nil"
    if isinstance(v, bool): return str(v).lower()
    if isinstance(v, str): return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list): return "{ " + ", ".join(map(luau, v)) + " }"
    return "{ " + ", ".join(f"{k} = {luau(x)}" for k, x in v.items() if x is not None) + " }"

def mod(c):
    o = ["--!nocheck", "-- Made by outils/catalogue.py from donnees/catalogue.json. Do not edit by hand.", "local Catalog = {}", "Catalog.items = {"]
    for cle, slot in SLOT.items():
        o.append(f"    {slot} = {{")
        for i in c[cle]:
            r, g, b = (int(i["couleur"][k:k + 2], 16) / 255 for k in (1, 3, 5))
            o.append("        " + luau({"id": i["id"], "piece": i["piece"], "source": i["source"], "fr": i["fr"], "en": i["en"], "say_fr": i["mot_fr"], "say_en": i["mot_en"], "forme": i.get("forme")})[:-2] + f", rgb = {{ {r:.3f}, {g:.3f}, {b:.3f} }} }},")
        o.append("    },")
    o += ["    shoe = {},", "}", "Catalog.looks = {"] + ["    " + luau(l) + "," for l in c["looks"]] + ["}", """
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
"""]
    return "\n".join(o)

def main():
    c = json.loads((R / "donnees/catalogue.json").read_text(encoding="utf-8")); controle(c)
    sorties = {MOD: mod(c), APP: "// Fait par outils/catalogue.py. Ne pas modifier a la main.\nexport default " + json.dumps(c, ensure_ascii=False, indent=1) + ";\n"}
    mauvais = 0
    for p, t in sorties.items():
        if "--verifier" in sys.argv:
            ok = p.exists() and p.read_text(encoding="utf-8") == t; mauvais += not ok; print("a jour" if ok else "A REFAIRE", p.relative_to(R))
        else:
            p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding="utf-8", newline="\n"); print("ecrit", p.relative_to(R))
    print({k: len(c[k]) for k in c}); sys.exit(1 if mauvais else 0)

if __name__ == "__main__": main()
