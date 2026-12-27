"""Recopie essai/ordre.json dans la boite aux lettres du jeu. A lancer dans un terminal hors de l'app Claude, qui a sa propre copie de LOCALAPPDATA."""
import os, time
S = r"D:\Kiffeur\essai\ordre.json"; B = os.path.expandvars(r"%LOCALAPPDATA%\VISE\custom_menu_cmd.json"); vu = None
os.makedirs(os.path.dirname(B), exist_ok=True); print("relais pret :", B, flush=True)
while True:
    try:
        d = open(S, "rb").read()
        if d and d != vu: open(B + ".tmp", "wb").write(d); os.replace(B + ".tmp", B); vu = d; print(time.strftime("%H:%M:%S"), d.decode()[:150], flush=True)
    except OSError: pass
    time.sleep(.05)
