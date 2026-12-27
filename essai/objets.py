"""Quels objets existent, et leur taille. Usage : objets.py [fichier de noms]. Resultat : objets.txt"""
import os, sys, time
R = r"D:\Kiffeur\runtime\native"; E = "D:\\Kiffeur\\essai\\"
log = lambda: open(R + r"\vise.log", encoding="utf-8", errors="replace").read().splitlines()
noms = open(sys.argv[1] if len(sys.argv) > 1 else E + "noms_objets.txt").read().split(); run = "O" + time.strftime("%H%M%S")
s = open(E + "objets.luau", encoding="utf-8").read().replace("@RUN@", run).replace("@NAMES@", ",".join('"%s"' % n for n in noms))
n0 = len(log()); p = R + r"\scripts\kiffeurs_objets.luau"; open(p, "w", encoding="utf-8", newline="\n").write(s); t = time.time()
while time.time() - t < 400:
    L = [x for x in log()[n0:] if "KIF " + run in x or "kiffeurs_objets" in x]
    if any(" FIN " in x or "[ERROR]" in x for x in L): break
    time.sleep(1)
os.remove(p); T = "\n".join(x.split(run + " ")[-1] for x in L); open(E + "objets.txt", "a", encoding="utf-8").write(T + "\n"); print(T[-7000:])
