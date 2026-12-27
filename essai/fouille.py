"""Fouille les tenues de modeles feminins. Usage : fouille.py [debut] [nombre]. Resultat ajoute a fouille.txt."""
import json, re, sys, time
R = r"D:\Kiffeur\runtime\native"
log = lambda: open(R + r"\vise.log", encoding="utf-8", errors="replace").read().splitlines()
P = json.load(open(r"D:\Kiffeur\catalogue\characters.json", encoding="utf-8"))
M = [p["model"] for p in P if p["gender"] in ("f", "x") and not re.search(r"_m_|_00_male", p["model"])]
M.sort(key=lambda m: (not m.startswith("player"), not m.startswith(("ie_emmob_f","cs_monalisa","ie_","ag_")), "_f_" not in m))
a, n = int(sys.argv[1]) if len(sys.argv) > 1 else 0, int(sys.argv[2]) if len(sys.argv) > 2 else 150
part = M[a:a + n]; print(len(M), "modeles,", len(part), "dans ce lot")
base = re.findall(r"matched target image:.*?base=(0x[0-9A-Fa-f]+)", "\n".join(log()))[-1]
run = "F" + time.strftime("%H%M%S")
s = open(r"D:\Kiffeur\essai\fouille.luau", encoding="utf-8").read()
for k, v in {"BASE": base, "RUN": run, "MODELS": ",".join('"%s"' % m for m in part)}.items(): s = s.replace("@%s@" % k, v)
n0 = len(log()); open(R + r"\scripts\kiffeurs_fouille.luau", "w", encoding="utf-8", newline="\n").write(s)
t = time.time(); L = []
while time.time() - t < 1500:
    L = [x for x in log()[n0:] if "KIF " + run in x or "kiffeurs_fouille" in x]
    if any(x.endswith("FIN") or "[ERROR]" in x for x in L): time.sleep(0.5); break
    time.sleep(1)
L = [x.split("KIF " + run + " ")[-1] for x in log()[n0:] if "KIF " + run in x or "kiffeurs_fouille" in x]
open(r"D:\Kiffeur\essai\fouille.txt", "a", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(x[:260] for x in L if not x.startswith("AVANCE"))[-9000:]); print(L[-2:] , "duree %.0f s" % (time.time() - t))
