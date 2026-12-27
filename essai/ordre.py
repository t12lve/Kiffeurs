"""Envoie un ordre au mod par la boite aux lettres, comme l'app. ordre.py "toe=or;act=view". Attend l'accuse de reception et la fin."""
import json, os, sys, time
B = r"D:\Kiffeur\essai\ordre.json"; E = r"D:\Kiffeur\runtime\native\scripts\.data\kiffeurs.json"
def etat():
    for _ in range(20):
        try: return json.load(open(E, encoding="utf-8"))["state"]
        except (ValueError, KeyError, OSError): time.sleep(.05)
def ordre(k, limite=15):
    n = int(time.time() * 10) % 1000000000; os.makedirs(os.path.dirname(B), exist_ok=True)
    json.dump({"menu_id": "kiffeurs", "k": "seq=%d;%s" % (n, k)}, open(B + ".tmp", "w"))
    for _ in range(40):
        try: os.replace(B + ".tmp", B); break
        except PermissionError: time.sleep(.02) # le relais lit au meme instant
    t = time.time(); encore = 2
    while time.time() - t < limite:
        s = etat()
        if s and s["ack"] != n and time.time() - t > encore: open(B, "a").write(" "); encore += 2 # le jeu rate parfois un message : l'app aussi renvoie
        if s and s["ack"] == n and s["state"] != "working" and time.time() - t > .6 and s["state"] == "idle": return s
        time.sleep(.1)
    return etat() | {"delai": True}
if __name__ == "__main__": print(json.dumps(ordre(sys.argv[1]), ensure_ascii=False))
