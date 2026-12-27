"""Trouve la tenue exacte des pieces empruntees de fouille.txt. Usage : reperer.py. Resultat : reperer.txt (et les pieces toujours chargees)."""
import re, time
R = r"D:\Kiffeur\runtime\native"; E = "D:\\Kiffeur\\essai\\"
log = lambda: open(R + r"\vise.log", encoding="utf-8", errors="replace").read().splitlines()
src = open(E + "fouille.luau", encoding="utf-8").read(); feet = src[src.index("local function rd("):src.index("local function variants(")]
jobs = {}
for l in open(E + "fouille.txt", encoding="utf-8"):
    m = re.match(r"PIECE (vernis|cheville) bt=0 piece=(\w+) modele=(\w+) tenues=([\w,]+)", l)
    if m and m[2] not in jobs: jobs[m[2]] = '{ "%s", "%s", "%s", { %s } }' % (m[2], m[1], m[3], ", ".join('"%s"' % o for o in m[4].split(",")))
base = re.findall(r"matched target image:.*?base=(0x[0-9A-Fa-f]+)", "\n".join(log()))[-1]; run = "R" + time.strftime("%H%M%S")
s = open(E + "reperer.luau", encoding="utf-8").read()
for k, v in {"BASE": base, "RUN": run, "JOBS": ", ".join(jobs.values()), "FEET": feet}.items(): s = s.replace("@%s@" % k, v)
n0 = len(log()); open(R + r"\scripts\kiffeurs_reperer.luau", "w", encoding="utf-8", newline="\n").write(s); t = time.time(); vu = 0
import os
while time.time() - t < 420:
    L = [x for x in log()[n0:] if "KIF " + run in x or "kiffeurs_reperer" in x]
    for x in L[vu:]:
        if " BASE " not in x: print(x[-160:], flush=True)
    if len(L) > vu: open(E + "reperer.txt", "w", encoding="utf-8").write("\n".join(x.split(run + " ")[-1] for x in L) + "\n")
    vu = len(L)
    if any(x.endswith("FIN") or "[ERROR]" in x for x in L): break
    time.sleep(1)
open(E + "reperer.txt", "w", encoding="utf-8").write("\n".join(x.split(run + " ")[-1] for x in L) + "\n"); print(len(L), "lignes, %.0f s" % (time.time() - t))
os.remove(R + r"\scripts\kiffeurs_reperer.luau")
