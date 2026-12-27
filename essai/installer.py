"""Installe le mod dans ma copie du jeu. --tout : catalogue d'essai avec toutes les pieces trouvees (reperer.txt)."""
import json, re, shutil, sys
from pathlib import Path
R = Path(r"D:\Kiffeur"); D = R / "runtime/native/packages/kiffeurs"
sys.path.insert(0, str(R / "outils")); import catalogue
shutil.copytree(R / "mod/kiffeurs", D, dirs_exist_ok=True)
if "--tout" in sys.argv:
    c = json.loads((R / "donnees/catalogue.json").read_text(encoding="utf-8")); c["looks"] = []
    premier = {m[1]: [m[2], m[3]] for l in open(R / "essai/fouille.txt", encoding="utf-8") if (m := re.match(r"PIECE \w+ bt=0 piece=(\w+) modele=(\w+) tenues=(\w+)", l))}
    toujours = {m[1] for l in open(R / "essai/fouille.txt", encoding="utf-8") if (m := re.match(r"PIECE main bt=0 piece=(\w+) modele=\(deja", l))}
    connus = {i["piece"] for k in ("vernis", "bijoux", "mains") for i in c[k]}
    for l in open(R / "essai/reperer.txt", encoding="utf-8"):
        m = re.match(r"(?:BASE|OU) (vernis|cheville|main) (?:bt=0 )?piece=(\w+)(?: modele=(\w+) tenue=(\w+))?", l)
        if not m or m[2] in connus or m[2] in ("71FA0D78", "843B3916") or m[4] == "aucune" or " bt=1 " in l: continue
        if m[1] == "main" and m[2] not in toujours: continue
        connus.add(m[2]); src = premier.get(m[2])
        c[{"vernis": "vernis", "cheville": "bijoux", "main": "mains"}[m[1]]].append(dict(id="x" + m[2].lower(), piece=m[2], couleur="#808080", fr=m[2], en=m[2], mot_fr="essai", mot_en="test", source=src))
    catalogue.controle(c); (D / "scripts/lib/catalog.luau").write_text(catalogue.mod(c), encoding="utf-8", newline="\n")
    json.dump(c, open(R / "essai/catalogue_essai.json", "w", encoding="utf-8"), indent=1); print({k: len(c[k]) for k in c})
print("installe :", D)
