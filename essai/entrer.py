"""Passe l'ecran titre de mon jeu et attend que Lucia soit la (etat ecrit par le mod). Usage : entrer.py"""
import json, os, subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai"); os.chdir(r"D:\Kiffeur\essai")
from keys import key
E = r"D:\Kiffeur\runtime\native\scripts\.data\kiffeurs.json"; L = r"D:\Kiffeur\runtime\native\vise.log"; t = time.time()
frais = lambda p: os.path.exists(p) and os.path.getmtime(p) > t - 5
while time.time() - t < 240 and not (frais(L) and "input_icons" in open(L, encoding="utf-8", errors="replace").read()): time.sleep(2)
time.sleep(12)
if subprocess.run([sys.executable, "calme.py"]).returncode: sys.exit("le joueur est occupe")
subprocess.run([sys.executable, "devant.py"]); key("enter", 5)
while time.time() - t < 400:
    try:
        if frais(E) and json.load(open(E, encoding="utf-8"))["state"]["why"] == "" and os.path.getmtime(E) > time.time() - 6: print("Lucia est la, %.0f s" % (time.time() - t)); sys.exit(0)
    except (ValueError, KeyError, OSError): pass
    time.sleep(1)
sys.exit("Lucia n'est pas la")
