"""Range les fichiers de ReShade et de ShutterSix de MA copie du lanceur, ou les remet. sans_reshade.py ranger|remettre"""
import os, shutil, sys
from pathlib import Path
R = Path(r"D:\Kiffeur\runtime"); A = Path(r"D:\Kiffeur\runtime\_range")
N = ["dxgi.dll", "ReShade.ini", "ReShade2.ini", "ReShade.log", "ReShade.log1", "ShutterSix_Default.ini", "ShutterSix_Pipe.addon64", "reshade-shaders", "plugins/ShutterSix.asi", "scripts/.data/kiffeurs.json", "packages/kiffeurs"]
L = [m + n for m in ("", "native/") for n in N]
if sys.argv[1] == "ranger":
    if A.exists(): sys.exit("deja range")
    for n in L:
        if os.path.lexists(R / n): (A / n).parent.mkdir(parents=True, exist_ok=True); os.rename(R / n, A / n); print("range", n)
else:
    for n in L:
        if os.path.lexists(A / n):
            if os.path.lexists(R / n): sys.exit(f"{n} est encore la")
            os.rename(A / n, R / n); print("remis", n)
    shutil.rmtree(A)
