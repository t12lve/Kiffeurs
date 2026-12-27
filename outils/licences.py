"""Ecrit companion/THIRD-PARTY.txt : les licences de la police et des bibliotheques Rust que contient Kiffeurs.exe."""
import json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parent.parent; C = R / "companion"
m = json.loads(subprocess.run(["cargo", "metadata", "--locked", "--format-version", "1", "--filter-platform", "x86_64-pc-windows-msvc", "--manifest-path", str(C / "Cargo.toml")], capture_output=True, check=True).stdout)
P = {p["id"]: p for p in m["packages"]}; N = {n["id"]: n for n in m["resolve"]["nodes"]}
vus, file = set(), list(m["workspace_members"])  # ce qui est compile dans le programme, sans les outils de compilation ni de test
while file:
    i = file.pop()
    if i in vus: continue
    vus.add(i); file += [d["pkg"] for d in N[i]["deps"] if any(k["kind"] is None for k in d["dep_kinds"])]
textes, sans = {}, []
for p in sorted((P[i] for i in vus if P[i]["source"]), key=lambda p: p["name"]):
    d = Path(p["manifest_path"]).parent; nom = f'{p["name"]} {p["version"]} ({p["license"]})'
    f = [x for x in sorted(d.iterdir()) if x.is_file() and x.name.upper().startswith(("LICEN", "COPYING", "NOTICE", "UNLICENSE"))]
    if not f: sans.append(nom + "  " + (p["repository"] or ""))
    for x in f: textes.setdefault(x.read_text(encoding="utf-8", errors="replace").strip().replace("\r\n", "\n"), []).append(nom)
trait = "=" * 78
t = ["Kiffeurs uses the work of other people. Thank you.\nKiffeurs utilise le travail d'autres personnes. Merci.", trait, "Typeface Archivo", trait, (C / "ui/fonts/OFL-Archivo.txt").read_text(encoding="utf-8").strip()]
for texte, noms in textes.items(): t += [trait, "\n".join(dict.fromkeys(noms)), trait, texte]
if sans: t += [trait, "Packages without a licence file of their own: the licence is the one they declare", trait, "\n".join(sans)]
(C / "THIRD-PARTY.txt").write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n"); print(len(vus) - 1, "bibliotheques,", len(textes), "textes,", len(sans), "sans fichier")
