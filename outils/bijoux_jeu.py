"""Convertit les bijoux au format du jeu avec stream_prop.py (VISE). python outils/bijoux_jeu.py DONNEUR.#dr DONNEUR.#typ SORTIE
Sans argument : controle a blanc avec le donneur d'exemple de VISE, dans un dossier temporaire. Ce donneur ne s'affiche pas dans le jeu."""
import json, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent; V = R / "_ref/vise/scripts/stream-prop"; B = R / "modeles/kiffeurs"
TEINTE = {"or": "2,3", "argent": "0,0", "noir": "4,1", "rubis": "4,4", "glace": "3,4", "fuchsia": "4,2", "perle": "0,1"} # colonne,ligne de la palette du donneur
essai = len(sys.argv) < 4
dr, typ, out = (V / "samples/sample_donor.#dr", V / "samples/sample_donor.#typ", Path(tempfile.mkdtemp())) if essai else map(Path, sys.argv[1:4])
plus = ["--dr-flags", "0x126B,0x731", "--typ-flags", "0x240,0x3", "--donor-model", "vise_sample_donor"] if essai else []
rates = 0
for b in json.loads((B / "bijoux.json").read_text("utf-8")):
    r = subprocess.run([sys.executable, "-I", V / "stream_prop.py", "--obj", B / (b["id"] + ".obj"), "--name", b["id"], "--out", out, "--donor-dr", dr, "--donor-typ", typ, *plus, "--palette", *[f"{m}={TEINTE[m]}" for m in b["matieres"]]], capture_output=True, text=True)
    f = out / "addon" / (b["id"] + ".zdr"); ok = r.returncode == 0 and f.exists(); rates += not ok
    print("ok " if ok else "ECHEC", b["id"], f.stat().st_size if ok else (r.stderr.strip().splitlines() or ["?"])[-1])
print("sortie", out); sys.exit(rates > 0)
