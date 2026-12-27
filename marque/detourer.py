"""Detoure le logo fourni (marque/source/logo_fourni.png) : fond retire, bords propres. Sorties : logo.png, pied.png, mot.png"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
im = lambda m: Image.fromarray((np.clip(m, 0, 1) * 255).round().astype("uint8"))
def flou(m, r): return np.asarray(im(m).filter(ImageFilter.GaussianBlur(r))).astype(float) / 255
def etendre(m, n): return np.asarray(im(m).filter(ImageFilter.MaxFilter(n))) > 127
def morceaux(m, n):
    """Garde les taches assez larges pour contenir un carre de n pixels ; le bruit part."""
    v = Image.fromarray(np.where(m, 255, 0).astype("uint8")).copy(); graines = np.asarray(v.filter(ImageFilter.MinFilter(n))) == 255
    while True:
        y, x = np.where(graines & (np.asarray(v) == 255))
        if not len(y): return np.asarray(v) == 128
        ImageDraw.floodfill(v, (int(x[0]), int(y[0])), 128)
def boucher(m):
    """Remplit les trous fermes."""
    v = Image.fromarray(np.where(np.pad(m, 1), 255, 0).astype("uint8")).copy(); ImageDraw.floodfill(v, (0, 0), 128); return (np.asarray(v) != 128)[1:-1, 1:-1]

I = np.asarray(Image.open("source/logo_fourni.png").convert("RGB").resize((1024, 1024), Image.LANCZOS).crop((90, 300, 940, 720))).astype(float); H, W = I.shape[:2]
# fond : le degrade sombre, prolonge sous le dessin
def lisse(m, r):
    k = np.exp(-.5 * (np.arange(-3 * r, 3 * r + 1) / r) ** 2); k /= k.sum()
    for axe in (0, 1): m = np.apply_along_axis(lambda v: np.convolve(np.pad(v, 3 * r, mode="edge"), k, "valid"), axe, m)
    return m
libre = (~etendre(I.max(2) > 62, 19)).astype(float); p = np.maximum(lisse(libre, 24), 1e-6)
B = np.stack([lisse(I[..., k] * libre, 24) / p for k in range(3)], 2)
d = np.abs(I - B).max(2); ZONE = np.arange(W)[None].repeat(H, 0) < 345 - 90
def calque(d, zone, bas, haut):
    a = np.clip((d - bas) / (haut - bas), 0, 1) * zone
    return a * etendre(morceaux(a > .25, 7), 5)
pied = calque(d, ZONE, 26, 80); plein = boucher(pied > .5); pied = np.maximum(pied, ~etendre(~plein, 5))
mot = calque(I.min(2), ~ZONE, 70, 175)                 # le blanc seul : la lueur rouge autour du I part
ongle = morceaux((I[..., 0] > 150) & (I[..., 1] < 90) & ~ZONE, 7); trou = boucher(mot > .5) & (mot <= .5) & etendre(ongle, 13); mot = np.maximum(mot, lisse((trou | ongle).astype(float), 1)); mot[trou] = 1
a = np.maximum(pied, mot); A = np.maximum(a, .02)[..., None]
F = np.where(a[..., None] > .02, (I - (1 - A) * B) / A, I)
O = Image.fromarray(np.dstack([np.clip(F, 0, 255), a * 255]).round().astype("uint8"))
def boite(m): y, x = np.where(m > .1); return tuple(int(v) for v in (x.min(), y.min(), x.max() + 1, y.max() + 1))
print("pied", boite(pied), "mot", boite(mot), "tout", boite(a))
O.crop(boite(a)).save("logo.png"); O.crop(boite(pied)).save("pied.png"); O.crop(boite(mot)).save("mot.png")
