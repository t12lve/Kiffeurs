"""Convertit les 120 modeles d'ongles longs 3D (10 par set : _l1.._l5, _r1.._r5) au format du jeu (.zdr + .ztyp)
via stream_prop.py (VISE) et genere la palette salon .dgtex (rose tendre, corail, bleu ciel, bordeaux, rubis).
Usage :
  python outils/ongles_jeu.py
  python outils/ongles_jeu.py DONNEUR.#dr DONNEUR.#typ SORTIE_STREAM
  python outils/ongles_jeu.py --courts   (seulement les 48 ongles courts _l4c, _l5c, _r4c, _r5c, avec les textures deja faites)
"""
from concurrent.futures import ThreadPoolExecutor
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw

R = Path(__file__).resolve().parent.parent
V = R / "_ref/vise/scripts/stream-prop"
VT = R / "_ref/vise/scripts/stream-texture"
B = R / "modeles/ongles"
sys.path.insert(0, str(V))
sys.path.insert(0, str(VT))
import dgtex  # noqa: E402
import drawable_write as dw  # noqa: E402
import ttpf  # noqa: E402
import zdr_slots  # noqa: E402

# Palette 5x5 du donneur Prop_Am_Camera_Action_01a.#dr (colonne,ligne 0..4)
TEINTE = {
    "rose":     "4,2",  # soft rosy salon pink (#FFC4D6 via private ADD palette)
    "blanc":    "2,4",  # crisp white (#FFFFFF)
    "perle":    "0,1",  # warm creamy pearl (#FAF3EC, dielectric in private ADD gloss_spec)
    "ciel":     "3,4",  # baby blue (#89CFF0)
    "royal":    "3,2",  # royal blue (#1B4FD8)
    "bordeaux": "4,3",  # deep burgundy wine (#5C0A1B)
    "corail":   "3,0",  # warm coral (#F26644)
    "noir":     "4,1",  # jet black (#101014)
    "rubis":    "4,4",  # glossy crimson ruby (#C40E2E)
    "or":       "2,3",  # warm gold (#E5B85C)
    "cristal":  "2,4",  # bright crystal facet (#FFFFFF)
}

SALON_SWATCHES = {
    (0, 0): (165, 167, 164), (1, 0): (170, 172, 162), (2, 0): (66, 50, 32),   (3, 0): (242, 102, 68),  (4, 0): (21, 79, 74),
    (0, 1): (218, 208, 200), (1, 1): (123, 125, 120), (2, 1): (18, 103, 87),  (3, 1): (82, 102, 109), (4, 1): (16, 16, 20),
    (0, 2): (63, 73, 93),    (1, 2): (115, 122, 142), (2, 2): (0, 113, 60),   (3, 2): (27, 79, 216),  (4, 2): (224, 156, 176),
    (0, 3): (51, 50, 51),    (1, 3): (45, 105, 66),   (2, 3): (229, 184, 92), (3, 3): (82, 42, 57),   (4, 3): (92, 10, 27),
    (0, 4): (239, 225, 82),  (1, 4): (228, 190, 8),   (2, 4): (226, 228, 234),(3, 4): (116, 182, 222),(4, 4): (196, 14, 46),
}


def _add_dgtex(pool_path: Path, template_key: str, png_path: Path, base_name: str, out_dgtex: Path) -> tuple[int, int]:
    import re
    out_dgtex.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(
        [
            sys.executable, "-I", str(VT / "stream_texture.py"), "add",
            "--pool", str(pool_path),
            "--template", template_key,
            "--png", str(png_path),
            "--name", base_name,
            "--out", str(out_dgtex),
        ],
        capture_output=True, text=True, check=True,
    )
    parsed = dgtex.read_dgtex(out_dgtex)
    assert parsed["action"] == dgtex.ADD
    assert sum(parsed["pieces"]) == len(parsed["data"])
    m = re.search(r"key\s+0x([0-9A-Fa-f]+),\s+nameHash\s+0x([0-9A-Fa-f]+)", r.stdout)
    assert m, f"Could not parse key/nameHash from: {r.stdout}"
    key64 = int(m.group(1), 16)
    nh32 = int(m.group(2), 16)
    assert key64 == parsed["key"]
    print(f"ok  ADD {out_dgtex.name} -> key=0x{key64:016X} nameHash=0x{nh32:08X} ({out_dgtex.stat().st_size} B)")
    return key64, nh32


def build_salon_palette_dgtex(game_dir: Path, out_dgtex: Path) -> tuple[int, int] | None:
    pool = game_dir / "data/ttdb/weapons/ttdb_weapons.ttpf"
    if not pool.is_file():
        print("WARN: game ttdb_weapons.ttpf not found; skipping salon palette .dgtex")
        return None
    im = Image.new("RGB", (256, 256))
    draw = ImageDraw.Draw(im)
    cw, ch = 256 / 5.0, 256 / 5.0
    for (c, r), rgb in SALON_SWATCHES.items():
        draw.rectangle([int(c * cw), int(r * ch), int((c + 1) * cw), int((r + 1) * ch)], fill=rgb)
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "salon_palette.png"
        im.save(png)
        return _add_dgtex(pool, "0xE017892000799099", png, "kiffeurs_ongles_palette", out_dgtex)


def build_gloss_spec_dgtex(game_dir: Path, out_dgtex: Path) -> tuple[int, int] | None:
    """Private ADD specular chart: uniform dielectric liquid-glass (R=0, G=4, B=255) on all nail cells,
    and metallic gold (R=230, G=18, B=255) on cell (2,3) only."""
    pool = game_dir / "data/ttdb/props/ttdb_props_3_3.ttpf"
    if not pool.is_file():
        print("WARN: game ttdb_props_3_3.ttpf not found; skipping gloss spec .dgtex")
        return None
    im = Image.new("RGB", (256, 256), (0, 4, 255))
    draw = ImageDraw.Draw(im)
    cw, ch = 256 / 5.0, 256 / 5.0
    draw.rectangle([int(2 * cw), int(3 * ch), int(3 * cw), int(4 * ch)], fill=(230, 18, 255))
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "gloss_spec.png"
        im.save(png)
        return _add_dgtex(pool, "0xDA95E4BA2104C48B", png, "kiffeurs_ongles_gloss_spec", out_dgtex)


# Orteils 4 et 5 : demi-longueur du lit et pente (TOE_BEDS de ongles.py)
LIT_COURT = {4: (0.0035, -0.262), 5: (0.00235, -0.403)}


def ongles_courts(items):
    """Meme ongle, meme couleur, sans longueur : pour les orteils qu'un bout ouvert ne laisse pas depasser."""
    out = []
    for item in items:
        if item["toe"] not in LIT_COURT:
            continue
        demi, pente = LIT_COURT[item["toe"]]
        lignes = (B / f"{item['id']}.obj").read_text("utf-8").splitlines()
        k = (demi + 0.0004) / max(float(l.split()[1]) for l in lignes if l.startswith("v "))
        for i, l in enumerate(lignes):
            if l.startswith("v "):
                x, y, z = map(float, l.split()[1:4])
                if x > 0:  # le bout recule le long du lit
                    lignes[i] = f"v {x * k:.6f} {y - pente * x * (1 - k):.6f} {z:.6f}"
        court = {**item, "id": item["id"] + "c"}
        (B / f"{court['id']}.obj").write_text("\n".join(lignes) + "\n", "utf-8")
        out.append(court)
    return out


def textures_faites() -> tuple[tuple[int, int], tuple[int, int]]:
    """Cles et noms des deux textures ajoutees, lus dans un ongle deja converti : les archives du jeu ne sont pas relues."""
    slots = {s["param"]: (s["key"], s["name_hash"]) for s in zdr_slots.read_slots((R / "mod/kiffeurs/stream/addon/kiffeurs_ongle_french_carre_l1.zdr").read_bytes())}
    return slots[0xC8E8C282], slots[0xC6F46E79]


def main():
    courts = "--courts" in sys.argv
    if len(sys.argv) >= 4:
        dr, typ, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    else:
        dr = R / "_ref/donneur/Prop_Am_Camera_Action_01a.#dr"
        typ = R / "_ref/donneur/am_electronics.#typ"
        out = R / "mod/kiffeurs/stream"

    if courts:
        pal_info, spec_info = textures_faites()
    else:
        game_dir = Path(r"E:\vodkaGTA\gamu\game")
        pal_info = build_salon_palette_dgtex(game_dir, R / "mod/kiffeurs/textures/ongles/kiffeurs_ongles_palette.dgtex")
        spec_info = build_gloss_spec_dgtex(game_dir, R / "mod/kiffeurs/textures/ongles/kiffeurs_ongles_gloss_spec.dgtex")

    addon_dir = out / "addon"
    addon_dir.mkdir(parents=True, exist_ok=True)
    removed = 0
    for stale in list(addon_dir.glob("kiffeurs_ongle_*_l25.*")) + list(addon_dir.glob("kiffeurs_ongle_*_r25.*")):
        if stale.suffix in (".zdr", ".ztyp"):
            stale.unlink()
            removed += 1
    if removed:
        print(f"Removed {removed} stale _l25/_r25 files from {addon_dir}")

    raw = json.loads((B / "ongles.json").read_text("utf-8"))
    items = raw["models"] if isinstance(raw, dict) else raw
    items = ongles_courts(items) if courts else items + ongles_courts(items)

    def compile_one(item):
        oid = item["id"]
        obj = B / f"{oid}.obj"
        mats = [f"{m}={TEINTE[m]}" for m in item["matieres"]]
        r = subprocess.run(
            [
                sys.executable, "-I", str(V / "stream_prop.py"),
                "--obj", str(obj),
                "--name", oid,
                "--out", str(out),
                "--donor-dr", str(dr),
                "--donor-typ", str(typ),
                "--palette", *mats,
            ],
            capture_output=True, text=True,
        )
        zdr_path = addon_dir / f"{oid}.zdr"
        ztyp_path = addon_dir / f"{oid}.ztyp"
        ok = r.returncode == 0 and zdr_path.exists() and ztyp_path.exists()
        if ok:
            data = dw.share_textures(zdr_path.read_bytes(), 2, 0, [dw.SPECULAR_TEX])
            patch = {}
            if pal_info:
                patch[0xC8E8C282] = pal_info
            if spec_info:
                patch[0xC6F46E79] = spec_info
            if patch:
                data = zdr_slots.patch_slots(data, patch)
            zdr_path.write_bytes(data)
            return oid, zdr_path.stat().st_size, None
        err = (r.stderr.strip().splitlines() or ["?"])[-1]
        return oid, 0, err

    rates = 0
    with ThreadPoolExecutor(max_workers=4) as pool:
        for oid, sz, err in pool.map(compile_one, items):
            if err is None:
                print(f"ok  {oid:32s} {sz:6d} B")
            else:
                rates += 1
                print(f"ERR {oid:32s} {err}")

    print(f"Total: {len(items) - rates}/{len(items)} OK -> {addon_dir}")
    return 1 if rates > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
