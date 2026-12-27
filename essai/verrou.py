"""Verrou commun aux sessions qui lancent le jeu. Usage : verrou.py prendre|rendre. Code 1 si le jeu est pris."""
import os, shutil, subprocess, sys, time
V = r"D:\_gta6_verrou"; MOI = "Mode pedicure Kiffeurs"
if sys.argv[1] == "prendre":
    jeux = [l.split(",")[0].strip('"') for l in subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True, text=True, errors="replace").stdout.splitlines()]
    jeux = [j for j in jeux if j.lower() in ("tequila.exe", "tequila-native.exe", "vodka.exe", "darner.exe", "beddie.exe")]
    if jeux: sys.exit("un jeu tourne deja : %s" % jeux)
    try: os.mkdir(V)
    except FileExistsError: sys.exit("verrou pris : " + open(V + r"\proprietaire.txt", encoding="utf-8", errors="replace").read())
    open(V + r"\proprietaire.txt", "w", encoding="utf-8").write("%s, %s, 30 min au plus\n" % (MOI, time.strftime("%Y-%m-%d %H:%M"))); print("verrou pris")
else:
    if MOI in open(V + r"\proprietaire.txt", encoding="utf-8").read(): shutil.rmtree(V); print("verrou rendu")
    else: sys.exit("ce verrou n'est pas a moi")
