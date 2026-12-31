"""Photographie les ongles pendant que Lucia marche. marche_photo.py CODE=nom ... : captures/marche_<nom>_<n>.jpg"""
import os, subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai"); os.chdir(r"D:\Kiffeur\essai")
from serie import photo
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_marche.luau"
def tache(c): open(F, "w", newline="\n").write('--!nocheck\nlocal fait = false\nvise.on_tick(function() if fait then return end; fait = true; pcall(vise.native.call, %s) end)' % c.replace("PED", 'vise.native.call("PLAYER::PLAYER_PED_ID", "->h")'))
for a in sys.argv[1:]:
    code, nom = a.split("="); subprocess.run([sys.executable, "chaussures.py", a], capture_output=True, env=os.environ | {"SERIE": "tmp"}); subprocess.run([sys.executable, "camera.py", ".36,.10,.12,44,SKEL_L_Toe0"])
    try:
        tache('"TASK::TASK_WANDER_STANDARD", "h,f32,i32->", PED, 40000.0, 0'); time.sleep(3)
        for n in range(12): photo("marche_%s_%d" % (nom, n)); time.sleep(.09)
        tache('"TASK::CLEAR_PED_TASKS", "h,b,b->", PED, true, false'); time.sleep(1.5)
    finally: os.path.exists(F) and os.remove(F)
