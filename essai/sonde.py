"""Pose la sonde dans scripts/ (rechargee a chaud par VISE), attend sa fin et affiche ses lignes. Usage : sonde.py ACTION [ARG]"""
import re, sys, time
T = r"E:\vodkaGTA\tequila"
log = lambda: open(T + r"\vise.log", encoding="utf-8", errors="replace").read()
base = re.findall(r"matched target image:.*?base=(0x[0-9A-Fa-f]+)", log())[-1]
run = time.strftime("%H%M%S")
s = open(r"D:\Kiffeur\essai\sonde.luau", encoding="utf-8").read()
for k, v in {"BASE": base, "RUN": run, "ACTION": sys.argv[1], "ARG": sys.argv[2] if len(sys.argv) > 2 else ""}.items(): s = s.replace("@%s@" % k, v)
open(T + r"\scripts\kiffeurs_sonde.luau", "w", encoding="utf-8", newline="\n").write(s)
t = time.time(); L = []; n0 = len(log().splitlines())
while time.time() - t < 12:
    L = [x for x in log().splitlines()[n0:] if "KIF " + run in x or "kiffeurs_sonde" in x]
    if any(x.endswith("FIN") or "[ERROR]" in x for x in L): time.sleep(0.3); break
    time.sleep(0.3)
print("\n".join(x.split("KIF " + run + " ")[-1] for x in L[-300:])); print("duree %.1f s" % (time.time() - t))
