"""Passe toutes les manucures, puis les 13 looks, et dit celles qui manquent. mains.py [tours]"""
import json, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import ordre, etat
C = json.load(open(r"D:\Kiffeur\donnees\catalogue.json", encoding="utf-8")); NU = {"toe": "own", "ank": "none", "ring": "own", "hand": "own"}
O = [{"hand": i["id"]} for i in C["mains"]] + [NU | {k: v for k, v in l.items() if k in NU} for l in C["looks"]]
rate = 0
for tour in range(int(sys.argv[1]) if len(sys.argv) > 1 else 1):
    for w in O:
        ordre(";".join(f"{k}={v}" for k, v in w.items())); t = time.time(); time.sleep(.4)
        while time.time() - t < 40:
            s = etat()
            bon = s["state"] == "idle" and all(s["worn"].get(k) == v or v in ("none", "own") for k, v in w.items())
            if bon or (s["state"] == "idle" and s["why"]): break
            time.sleep(.2)
        ok = bon and not s["why"]; rate += not ok
        print("%.1f s" % (time.time() - t), "ok " if ok else "NON", w, "" if ok else (s["state"], s["why"], s["worn"]), flush=True)
print("rate :", rate)
