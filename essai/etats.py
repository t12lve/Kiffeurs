"""Met Lucia dans une situation du jeu et suit ce que Kiffeurs en dit. etats.py voiture|descendre|mort|jason|lucia [secondes] [ordre a envoyer apres 4 s]"""
import json, os, shutil, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import ordre
D = r"D:\Kiffeur\runtime\native\scripts"; F = D + r"\kiffeurs_etats.luau"; S = D + r"\.data\kiffeurs.json"; X = D + r"\protagonist_switcher.luau"
quoi, duree, apres = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 15, sys.argv[3] if len(sys.argv) > 3 else None
HAUT = '''--!nocheck
local fait, N = false, vise.native.call
vise.on_tick(function() if fait then return end; fait = true
    local ped = N("PLAYER::PLAYER_PED_ID", "->h")
    local ok, e = pcall(function() %s end); vise.log("KIF ETAT " .. tostring(ok) .. " " .. tostring(e)) end)'''
CODES = {
    "voiture": '''local x, y, z = N("ENTITY::GET_ENTITY_COORDS", "h,b->v3", ped, true)
        local v = N("VEHICLE::GET_CLOSEST_VEHICLE", "v3,f32,u64,i32->h", x, y, z, 150.0, 0, 70)
        vise.log("KIF ETAT vehicule " .. tostring(v)); N("PED::SET_PED_INTO_VEHICLE", "h,h,i32->", ped, v, -1)''',
    "descendre": 'N("TASK::TASK_LEAVE_ANY_VEHICLE", "h,i32,i32->", ped, 0, 0)',
    "mort": 'N("ENTITY::SET_ENTITY_HEALTH", "h,i32,u64,u64,b,b->", ped, 0, "0x0000000000000000", "0x0000000000000000", false, false)',
    "jason": 'vise.wait(1500); vise.events.emit("protagonist:swap", "jason")', "lucia": 'vise.wait(1500); vise.events.emit("protagonist:swap", "lucia")'}
def etat():
    for _ in range(20):
        try: return json.load(open(S, encoding="utf-8"))["state"]
        except (ValueError, KeyError, OSError): time.sleep(.05)
L = r"D:\Kiffeur\runtime\native\vise.log"; debut = os.path.getsize(L)
try:
    if quoi in ("jason", "lucia"): shutil.copy(D + r"\examples\protagonist_switcher.luau", X)
    open(F, "w", encoding="utf-8", newline="\n").write(HAUT % CODES[quoi])
    t = time.time(); vu = None
    while time.time() - t < duree:
        if apres and time.time() - t > 4: ordre(apres); print("%4.1f s ordre %s" % (time.time() - t, apres)); apres = None
        e = etat(); k = (e["state"], e["why"], e["lucia"], e["view"], json.dumps(e["want"]), json.dumps(e["worn"]))
        if k != vu: print("%4.1f s" % (time.time() - t), *k); vu = k
        time.sleep(.2)
finally:
    for p in (F, X): os.path.exists(p) and os.remove(p)
with open(L, encoding="utf-8", errors="replace") as f: f.seek(debut); print("".join(l for l in f if "KIF ETAT" in l or "protagonist_sw" in l or "kiffeurs" in l.lower() and "error" in l.lower()))
