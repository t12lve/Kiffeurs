"""Fabrique les images du mod (mod/kiffeurs/assets), de l'app (companion/ui/img) et ses icones, depuis marque/. Demande Chrome pour les SVG."""
import shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parent.parent; M = R / "marque"; A = R / "mod/kiffeurs/assets"; I = R / "companion/app/icons"; U = R / "companion/ui/img"
for d in (A, I, U): d.mkdir(parents=True, exist_ok=True)
subprocess.run([sys.executable, M / "main.py"], check=True)
OUTIL = Path.home() / ".claude/skills/logo-design/scripts/render_png.py"
for svg in sorted((M / "jeu").glob("*.svg")):
    subprocess.run([sys.executable, OUTIL, svg, "-o", A / (svg.stem + ".png"), "--size", "48" if svg.stem == "heart" else "384"], check=True, stdout=subprocess.DEVNULL)

# en-tete : le logo fourni, detoure
logo = Image.open(M / "logo.png"); logo.save(U / "logo.png")
t = Image.new("RGBA", (820, 176)); p = Image.open(M / "pied.png"); t.alpha_composite(p.resize((98, 176), Image.LANCZOS)); m = Image.open(M / "mot.png"); t.alpha_composite(m.resize((690, 156), Image.LANCZOS), (124, 10)); t.save(A / "wordmark.png")

# le pied du logo en calques : peau, ongles et chaine (gris, teintes par le mod), reflets
pied = Image.open(M / "pied.png"); P = np.asarray(pied).astype(float); rgb, al = P[..., :3], P[..., 3:] / 255
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; H, W = r.shape; y = np.arange(H)[:, None].repeat(W, 1) / H
doux = lambda m, t=3: np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(t)).filter(ImageFilter.GaussianBlur(.8))).astype(float) / 255
rouge = (r - g > 95) & (b > g - 25) & (y < .35) & (al[..., 0] > .5)
v = Image.fromarray((np.pad(rouge, 1) * 255).astype("uint8")).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).copy(); ImageDraw.floodfill(v, (0, 0), 128)
plein = (np.asarray(v) != 128)[1:-1, 1:-1]                       # les reflets clairs sont dans l'ongle
ongles = doux(plein); lum = rgb @ [.299, .587, .114]
base_o = np.clip(lum / np.median(lum[plein]) * .86, .45, 1) * 255
reflet = np.clip((np.minimum(g, b) - 95) / 90, 0, 1) * plein * .8
bande = (y > .70) & (y < .96); or_ = bande & (r - b > 95) & (r > 150) & (g > b + 55) & (al[..., 0] > .3)
v = Image.fromarray((np.pad(or_, 1) * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3)).copy(); ImageDraw.floodfill(v, (0, 0), 128)
chaine = doux((np.asarray(v) != 128)[1:-1, 1:-1], 1); base_c = np.clip(lum / np.percentile(lum[or_], 75) * .95, .3, 1) * 255
# peau sans la chaine : chaque ligne est reprise entre la ligne du dessus et celle du dessous, bord a bord
nue = P.copy(); ys = np.where((chaine > .05).any(1))[0]; h, k = ys[0] - 5, min(ys[-1] + 4, H - 1)
bords = lambda j: (np.argmax(P[j, :, 3] > 127), W - 1 - np.argmax(P[j, ::-1, 3] > 127))
(g0, d0), (g1, d1) = bords(h), bords(k)
for j in range(h, k + 1):
    t = (j - h) / (k - h); gj, dj = g0 + (g1 - g0) * t, d0 + (d1 - d0) * t; u = (np.arange(W) - gj) / (dj - gj)
    lire = lambda q, g_, d_: np.stack([np.interp(g_ + 1 + np.clip(u, 0, 1) * (d_ - g_ - 2), np.arange(W), P[q, :, c]) for c in range(3)], 1)
    nue[j, :, :3] = lire(h, g0, d0) * (1 - t) + lire(k, g1, d1) * t
    nue[j, :, 3] = 255 * np.clip(np.minimum(np.arange(W) - gj, dj - np.arange(W)) + .5, 0, 1)
def poser(nom, coul, alpha):
    im = Image.fromarray(np.dstack([np.clip(coul, 0, 255) if coul.ndim == 3 else np.dstack([coul] * 3), alpha * 255]).round().astype("uint8"))
    c = Image.new("RGBA", (384, 384)); c.paste(im, ((384 - W) // 2, (384 - H) // 2)); c.save(A / (nom + ".png"))
poser("foot", nue[..., :3], nue[..., 3] / 255); poser("foot_nails", base_o, ongles); poser("foot_shine", np.full((H, W), 255.), reflet); poser("chain", base_c, chaine)
# les bagues : un arc d'argent tresse a la base de chaque orteil (centre x, y, demi-largeur, dans pied.png)
for n, (cx, cy, l) in enumerate(((31, 66, 27), (81, 58, 14.5), (115, 66, 13)), 1):
    k = 8; c = Image.new("RGBA", (W * k, H * k)); d = ImageDraw.Draw(c); boite = lambda e: [(cx - l - e) * k, (cy - l * .38 - e) * k, (cx + l + e) * k, (cy + l * .38 + e) * k]
    d.arc(boite(1.6), 8, 172, "#4A4C52", round(7.4 * k)); d.arc(boite(.8), 10, 170, "#D5D8DE", round(5.6 * k))
    for a in range(14, 168, 11): d.arc(boite(.8), a, a + 2, "#7C8088", round(5.6 * k))
    d.arc(boite(-.8), 60, 118, "#FFFFFF", round(1.4 * k)); c = c.resize((W, H), Image.LANCZOS)
    f = Image.new("RGBA", (384, 384)); f.paste(c, ((384 - W) // 2, (384 - H) // 2)); f.save(A / f"ring{n}.png")
for n in ("ring1", "ring2", "ring3", "foot", "foot_nails", "foot_shine", "chain", "hand", "hand_nails", "hand_shine", "heart"): shutil.copy(A / (n + ".png"), U)

# icones : les orteils du logo sur fond nuit ; de pres pour les petites tailles
def icone(n, large, haut, gauche):
    s = 4 if n < 64 else 2; N = n * s; k = N * large / W; p = pied.resize((round(W * k), round(H * k)), Image.LANCZOS)
    f = Image.new("RGBA", (N, N), "#1E2126"); f.alpha_composite(p, (max(0, round(N * gauche)), round(N * haut)))
    m = Image.new("L", (N, N)); ImageDraw.Draw(m).rounded_rectangle((0, 0, N - 1, N - 1), N * .2, fill=255); f.putalpha(m); return f.resize((n, n), Image.LANCZOS)
grande = lambda n: icone(n, .84, .14, .08)
petite = lambda n: icone(n, 1.9, .08, .06)
tailles = {n: petite(n) if n < 48 else grande(n) for n in (16, 24, 32, 48, 64, 128, 256, 512)}
tailles[512].save(I / "icon.png"); tailles[128].save(I / "128x128.png"); tailles[32].save(I / "32x32.png")
tailles[256].save(I / "icon.ico", sizes=[(n, n) for n in (16, 24, 32, 48, 64, 128, 256)], append_images=[tailles[n] for n in (16, 24, 32, 48, 64, 128)])
print("ok", W, H)
