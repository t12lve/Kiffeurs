"""Monte le film des nouveautes 1.2.0 a partir des images de essai/tournage.py. python outils/film_ongles.py
Sortie : promo/v1_2_nuit_plage/kiffeurs_v1_2_nuit_plage.mp4 (1080p, 24 i/s, 6 poses par seconde, calees sur la boucle de outils/musique_pieds.py)."""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = R + "/essai/captures/film/"; S = R + "/promo/v1_2_nuit_plage/"; os.makedirs(S, exist_ok=True)
notes = json.load(open(F + "notes.json")); ongles = {o["id"]: o for o in json.load(open(R + "/donnees/catalogue.json", encoding="utf-8"))["ongles"]}
def police(t, g):
    f = ImageFont.truetype(R + "/companion/ui/fonts/Archivo.woff2", t); f.set_variation_by_axes([g]); return f
GRAND, MOYEN, NOM = police(68, 700), police(38, 500), police(34, 600)
logo = Image.open(R + "/marque/logo.png").convert("RGBA")
voile = Image.new("L", (1, 1080)); voile.putdata([int(235 * min(1, max(0, (380 - y) / 230))) for y in range(1080)]); voile = voile.resize((1920, 1080))
def plan(nom, en="", fr="", style=True):
    im = Image.open(F + nom + ".jpg").convert("RGB").resize((1920, 1080), Image.LANCZOS)
    if en: im.paste((12, 13, 16), (0, 0), voile)
    d = ImageDraw.Draw(im)
    if en: d.text((96, 118), en, "#f4f5f8", GRAND, anchor="ls"); d.text((96, 178), fr, "#dfe2e8", MOYEN, anchor="ls")
    if style:
        o = ongles[notes[nom]["style"]]; x = 1824; d.text((x, 118), o["en"], "#f4f5f8", NOM, anchor="rs"); d.text((x, 172), o["fr"], "#dfe2e8", police(28, 500), anchor="rs")
        g = x - max(d.textlength(o["en"], NOM), d.textlength(o["fr"], police(28, 500))) - 84
        d.rounded_rectangle((g, 84, g + 56, 174), 10, o["couleur"], "#f4f5f8", 2)
        if "couleur2" in o: d.rounded_rectangle((g + 2, 142, g + 54, 172), 8, o["couleur2"])
    return im
def carton(nom, *lignes):
    im = Image.open(F + nom + ".jpg").convert("RGB").resize((1920, 1080), Image.LANCZOS); im = Image.blend(im, Image.new("RGB", im.size, (12, 13, 16)), .35)
    l = logo.resize((900, 398), Image.LANCZOS); im.paste(l, (510, 230), l); d = ImageDraw.Draw(im)
    for i, (t, f, c) in enumerate(lignes): d.text((960, 750 + i * 66), t, c, f, anchor="ms")
    return im
serie = lambda p: sorted(k for k in notes if k.startswith(p + "_"))
B, G = "#f4f5f8", "#c3c8d2"; suite = [] # (image, nombre de poses) ; 3 poses = 1 temps, 12 = 1 mesure
suite += [(plan("decor_00", style=False), 3), (plan("decor_01", style=False), 3), (plan("decor_02", style=False), 3), (carton("decor_02", ("1.2.0: 3D nails for Lucia", GRAND, B), ("1.2.0 : des ongles 3D pour Lucia", MOYEN, G)), 9)]
suite += [(plan(n, style=False), 1) for n in serie("approche")[2:]]
def bloc(p, en, fr, poses, pas=1):
    s = serie(p)[::pas]; k = [1] * len(s)
    for i in range(poses - len(s)): k[-1 - i % 2] += 1
    suite.extend((plan(n, en, fr), q) for n, q in zip(s, k))
bloc("nus", "12 sets of 3D nails", "12 styles d'ongles en 3D", 24)
bloc("reflets", "12 sets of 3D nails", "12 styles d'ongles en 3D", 12, 2)
bloc("eclat", "The gloss follows the light", "Le vernis suit la lumière", 24)
bloc("chaussures", "Nails now fit open shoes", "Les ongles suivent les chaussures ouvertes", 24)
bloc("courts", "Short nails match the long ones", "Les ongles courts ont la même couleur", 18)
suite.append((carton("decor_02", ("Free mod for GTA VI. Press O in game.", GRAND, B), ("Mod gratuit pour GTA VI. Touche O en jeu.", MOYEN, G)), 18))
total = sum(q for _, q in suite); duree = total / 6; print(total, "poses", duree, "s")
assert total % 48 == 0 # un nombre entier de boucles de 8 s
son = S + "son/i_love_feets_boucle.wav"; sortie = S + "kiffeurs_v1_2_nuit_plage.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "6", "-i", "-", "-stream_loop", "-1", "-i", son, "-t", str(duree), "-r", "24", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sortie], stdin=subprocess.PIPE)
for im, q in suite:
    for _ in range(q): p.stdin.write(im.tobytes())
p.stdin.close(); assert p.wait() == 0; suite[3][0].save(S + "affiche.jpg", quality=92)
