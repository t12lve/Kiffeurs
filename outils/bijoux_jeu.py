"""Convertit les bijoux au format du jeu avec stream_prop.py (VISE). python outils/bijoux_jeu.py DONNEUR.#dr DONNEUR.#typ SORTIE
Sans argument : controle a blanc avec le donneur d'exemple de VISE, dans un dossier temporaire. Ce donneur ne s'affiche pas dans le jeu."""
import json, struct, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent; V = R / "_ref/vise/scripts/stream-prop"; B = R / "modeles/kiffeurs"
sys.path.insert(0, str(V)); import drawable_write as dw, rsc8, zdr
TEINTE = {"or": "2,3", "argent": "0,1", "noir": "4,1", "rubis": "4,4", "glace": "3,4", "fuchsia": "4,2", "perle": "2,4"} # colonne,ligne de la palette du donneur

def finition(d, or_):
    """La palette du donneur est mate. Choix faits a l'oeil, en jeu. Sans or : la brillance de la matiere 2 (argent poli, pierres
    luisantes, cuir mat). Avec or : l'image des couleurs sert aussi de brillance, l'or devient metallique.
    Une seule matiere pour tout le bijou : le donneur n'a qu'une geometrie opaque, la matiere 2 est du verre."""
    if not or_: return dw.share_textures(d, 2, 0, [dw.SPECULAR_TEX])
    res = zdr.Resource(d[rsc8.HEADER_SIZE:], struct.unpack_from("<4I", d)[2] & rsc8.SYSTEM_SIZE_MASK)
    t = dw.texture_records(res, res.sp(res.sp(zdr.Drawable(res).group + 16))); a, b = t[dw.DIFFUSE_TEX], t[dw.SPECULAR_TEX]
    res.sys[b - 8:b - 4] = res.sys[a - 8:a - 4]; res.sys[b + 8:b + 16] = res.sys[a + 8:a + 16]
    return d[:rsc8.HEADER_SIZE] + bytes(res.sys) + bytes(res.gfx)

essai = len(sys.argv) < 4
dr, typ, out = (V / "samples/sample_donor.#dr", V / "samples/sample_donor.#typ", Path(tempfile.mkdtemp())) if essai else map(Path, sys.argv[1:4])
plus = ["--dr-flags", "0x126B,0x731", "--typ-flags", "0x240,0x3", "--donor-model", "vise_sample_donor"] if essai else []
rates = 0
for b in json.loads((B / "bijoux.json").read_text("utf-8")):
    r = subprocess.run([sys.executable, "-I", V / "stream_prop.py", "--obj", B / (b["id"] + ".obj"), "--name", b["id"], "--out", out, "--donor-dr", dr, "--donor-typ", typ, *plus, "--palette", *[f"{m}={TEINTE[m]}" for m in b["matieres"]]], capture_output=True, text=True)
    f = out / "addon" / (b["id"] + ".zdr"); ok = r.returncode == 0 and f.exists(); rates += not ok
    if ok and not essai: f.write_bytes(finition(f.read_bytes(), "or" in b["matieres"]))
    print("ok " if ok else "ECHEC", b["id"], f.stat().st_size if ok else (r.stderr.strip().splitlines() or ["?"])[-1])
print("sortie", out); sys.exit(rates > 0)
