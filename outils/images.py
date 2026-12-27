"""Rend les dessins de marque/ en PNG pour le mod (mod/kiffeurs/assets) et les icones de l'app. Demande Chrome."""
import subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
OUTIL = Path.home() / ".claude/skills/logo-design/scripts/render_png.py"
def rendre(svg, png, *args): png.parent.mkdir(parents=True, exist_ok=True); subprocess.run([sys.executable, OUTIL, svg, "-o", png, *map(str, args)], check=True, stdout=subprocess.DEVNULL)
A = R / "mod/kiffeurs/assets"
for svg in sorted((R / "marque/jeu").glob("*.svg")): rendre(svg, A / (svg.stem + ".png"), "--size", 48 if svg.stem == "heart" else 384)
rendre(R / "marque/logo_sombre.svg", A / "wordmark.png", "--width", 820, "--height", 176)
I = R / "companion/app/icons"
rendre(R / "marque/icone.svg", I / "icon.png", "--size", 512); rendre(R / "marque/icone.svg", I / "128x128.png", "--size", 128); rendre(R / "marque/icone_petite.svg", I / "32x32.png", "--size", 32)
from PIL import Image
im = Image.open(I / "icon.png").convert("RGBA"); petites = []
for n in (16, 24, 32): rendre(R / "marque/icone_petite.svg", I / f"_{n}.png", "--size", n); petites.append(Image.open(I / f"_{n}.png").convert("RGBA").copy()); (I / f"_{n}.png").unlink()
grandes = [im.resize((n, n), Image.LANCZOS) for n in (48, 64, 128, 256)]
grandes[-1].save(I / "icon.ico", sizes=[(n, n) for n in (16, 24, 32, 48, 64, 128, 256)], append_images=petites + grandes[:-1])
print("ok")
