"""Fabrique les images de l'assistant d'installation (installeur/images) depuis marque/. Memes tailles que ShutterSix."""
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parent.parent; M = R / "marque"; D = R / "installeur/images"; D.mkdir(parents=True, exist_ok=True)
pied, mot = Image.open(M / "pied.png"), Image.open(M / "mot.png"); FOND, ROUGE = "#16181B", "#E0245E"
def pose(f, im, haut, y): im = im.resize((round(im.width * haut / im.height), haut), Image.LANCZOS); f.alpha_composite(im, ((f.width - im.width) // 2, y))
cote = Image.new("RGBA", (328, 628), FOND); pose(cote, pied, 340, 84); pose(cote, mot, 58, 462)
ImageDraw.Draw(cote).rectangle((136, 546, 191, 549), fill=ROUGE)
petit = Image.new("RGBA", (110, 116), FOND); pose(petit, pied, 100, 8)
for nom, im in (("cote", cote), ("petit", petit)):
    im = im.convert("RGB"); im.save(D / f"{nom}@2x.bmp"); im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(D / f"{nom}.bmp")
print("ok", D)
