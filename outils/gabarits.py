"""Place les ongles 3D de chaque gabarit de chaussure : met a jour donnees/shoe_profiles.json, puis les lignes « spots » de
mod/kiffeurs/scripts/lib/shoe_profiles.luau. Les ecarts avec le pied nu sont mesures en jeu (essai/mesure_ongles.py).
Un orteil absent de « toes » porte l'ongle court de la meme couleur (modeles _l4c, _l5c, _r4c, _r5c).
Usage : python outils/gabarits.py"""
import json
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
JSON, LUAU = R / "donnees/shoe_profiles.json", R / "mod/kiffeurs/scripts/lib/shoe_profiles.luau"
NUS = json.loads((R / "modeles/ongles/ongles.json").read_text("utf-8"))["bare_spots"]
# Orteils 1 a 5 : x, y, z (vers le gros orteil) en mm, rz en degres
POSES = {
    "nu": [(0, 0, 0, 0)] * 5,
    "leve": [(2.5, 10.0, 0.2, 0)] * 5,
    "serre": [(2.7, 9.7, -2.6, -2), (2.2, 9.9, 0.6, -5), (2.1, 9.9, 3.0, -2), (1.9, 9.9, 5.4, -5), (1.8, 10.1, 7.5, 0)],
}
# Avec des talons, les orteils suivent l'os du pied, pas les leurs : place dans le repere de SKEL_L/R_Foot, en mm, et memes angles pour tous
TALON = [(196.1, -55.6, 17.5), (195.9, -62.5, -2.9), (189.7, -65.3, -15.3), (180.1, -72.6, -28.5), (171.8, -80.9, -37.8)]
LEVES = ("flat_fb_6mm", "flat_peep4_5mm")
MARGE = 0.5  # mm : la peau ne perce plus l'ongle


def place(cle, pose):
    s = NUS[cle]
    cote = 1 if s["side"] == "L" else -1
    if pose == "talon":
        x, y, z = TALON[s["toe"] - 1]
        return {**s, "bone": f"SKEL_{s['side']}_Foot", "x": round(x / 1000, 6), "y": round((y + MARGE) / 1000, 6), "z": round(cote * z / 1000, 6), "ry": cote * (10.0 if s["toe"] == 1 else 6.3), "rz": 13.3}
    dx, dy, dz, rz = POSES[pose][s["toe"] - 1]
    return {**s, "x": round(s["x"] + dx / 1000, 6), "y": round(s["y"] + (dy + MARGE) / 1000, 6), "z": round(s["z"] + cote * dz / 1000, 6), "rz": float(rz)}


def bloc(spots, marge):
    return "".join(
        f'{marge}{{ suffix = "{s["suffix"]}", bone = "{s["bone"]}", toe = {s["toe"]}, side = "{s["side"]}", '
        + ", ".join(f"{c} = {s[c]:g}" for c in ("scale", "x", "y", "z", "rx", "ry", "rz")) + " },\n" for s in spots)


def main():
    data = json.loads(JSON.read_text("utf-8"))
    luau = LUAU.read_text("utf-8")
    blocs = {"bare": bloc([place(c, "nu") for c in NUS], " " * 8)}
    for nom, g in data["templates"].items():
        pose = "leve" if nom in LEVES else "serre" if nom.startswith("flat") else "talon"
        for cle in g["spots"]:
            s = place(cle, pose)
            g["spots"][cle] = {"visible": True, **s, "suffix": s["suffix"] + ("" if s["toe"] in g["toes"] else "c")}
        blocs[nom] = bloc(g["spots"].values(), " " * 12)
    for nom, b in blocs.items():
        luau, n = re.subn(rf'(id = "{nom}",.*?spots = \{{\n)(?: *\{{ suffix = [^\n]*\n)+', lambda m: m[1] + b, luau, count=1, flags=re.S)
        assert n == 1, nom
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2), "utf-8", newline="\r\n")
    LUAU.write_text(luau, "utf-8", newline="\n")


if __name__ == "__main__":
    main()
