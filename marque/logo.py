"""Construit le logo Kiffeurs et les dessins du tiroir. Sorties SVG dans marque/ et marque/jeu/. Usage : python logo.py"""
import math, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("jeu", exist_ok=True)
ENCRE, CLAIR, ROSE = "#0F1012", "#F4EDE6", "#E0245E"
C = .5523
f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")

def rangee(doigts, bas, bombe=1.16):
    """Des orteils (ou des doigts) cote a cote : (x, largeur, haut, fond de la fente a droite)."""
    d = f"M{doigts[0][0]} {bas}"
    for i, (x, w, t, creux) in enumerate(doigts):
        r = w / 2; k = r * bombe                   # sommet plus haut qu'un demi-cercle : un orteil, pas un tuyau
        d += f"V{f(t+k)}C{f(x)} {f(t+k-k*C)} {f(x+r-r*C)} {t} {f(x+r)} {t}S{f(x+w)} {f(t+k-k*C)} {f(x+w)} {f(t+k)}"
        if creux:
            g = doigts[i+1][0] - (x + w); d += f"V{creux}A{f(g/2)} {f(g/2)} 0 0 0 {f(x+w+g)} {creux}"
    return d
def ongle(x, w, t, part=.66, haut=1.12, marge=.2):
    nw = w * part; nx = x + (w - nw) / 2; ny = t + w * marge; h = nw * haut; r = nw / 2; b = nw * .3; k = r * 1.1
    return (f"M{f(nx)} {f(ny+k)}C{f(nx)} {f(ny+k-k*C)} {f(nx+r-r*C)} {f(ny)} {f(nx+r)} {f(ny)}S{f(nx+nw)} {f(ny+k-k*C)} {f(nx+nw)} {f(ny+k)}"
            f"V{f(ny+h-b)}Q{f(nx+nw)} {f(ny+h)} {f(nx+nw-b)} {f(ny+h)}H{f(nx+b)}Q{f(nx)} {f(ny+h)} {f(nx)} {f(ny+h-b)}Z")

# --- le pied ---
ORTEILS = [(20, 72, 44, 150), (98, 41, 40, 146), (145, 37, 57, 150), (188, 32, 82, 160), (226, 26, 112, 0)]
def pied(bas=256): return rangee(ORTEILS, bas) + f"V{f(bas-44)}C252 {f(bas-20)} 246 {f(bas-8)} 243 {bas}Z"
ongles = "".join(ongle(x, w, t) for x, w, t, _ in ORTEILS)

# --- le mot : trait de 40, angles ronds comme un orteil ; le I est un orteil verni ---
LETTRES = {
    "K": (126, "M20 28V228M118 4L36 144M58 112L120 252"),
    "F": (92, "M20 228V48H92M20 132H80"),
    "E": (94, "M94 48H20V208H94M20 128H82"),
    "U": (120, "M20 28V168A40 40 0 0 0 100 168V28"),
    "R": (122, "M20 228V48H60A42 42 0 0 1 60 132H20M58 132L112 252"),
    "S": (116, "M97 84A38 36 0 0 0 60 48H56A36 40 0 0 0 56 128H60A36 40 0 0 1 60 208H56A38 36 0 0 1 19 172"),
}
L, x = "", 0
for ch in "KIFFEURS":
    if ch == "I": I = (x + 2, 52); x += 70; continue
    w, d = LETTRES[ch]; L += f'<path transform="translate({x} 0)" d="{d}"/>'; x += w + (8 if ch in "FK" else 16)
W = x - 16
def orteil(x, w, bas=228, haut=20): return rangee([(x, w, haut, 0)], bas) + f"V{bas}Z"

def ecrire(nom, vb, corps): open(nom, "w", encoding="utf-8", newline="\n").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img"><title>Kiffeurs</title>{corps}</svg>\n')
def P(d, c, r=""): return f'<path fill="{c}"{r} d="{d}"/>'
def mot(c, v=None):
    corps = f'<clipPath id="l"><path d="M0 28H1000V228H0Z"/></clipPath><g clip-path="url(#l)" fill="none" stroke="{c}" stroke-width="40" stroke-linejoin="round">{L}</g>'
    return corps + (P(orteil(*I), c) + P(ongle(*I, 20), v) if v else P(orteil(*I) + ongle(*I, 20), c, EO))
EO = ' fill-rule="evenodd"'
for nom, corps in (("clair", P(pied(), ENCRE) + P(ongles, ROSE)), ("sombre", P(pied(), CLAIR) + P(ongles, ROSE)), ("noir", P(pied() + ongles, "#000", EO)), ("blanc", P(pied() + ongles, "#fff", EO))):
    ecrire(f"symbole_{nom}.svg", "0 0 272 272", f'<g transform="translate(0 16)">{corps}</g>')
for nom, c, v in (("clair", ENCRE, ROSE), ("sombre", CLAIR, ROSE), ("noir", "#000", None), ("blanc", "#fff", None)): ecrire(f"mot_{nom}.svg", f"0 0 {f(W)} 248", mot(c, v))
for nom, c in (("clair", ENCRE), ("sombre", CLAIR)):
    ecrire(f"logo_{nom}.svg", f"0 0 {f(W+290)} 256", f'<g transform="translate(-14 0) scale(.92)">{P(pied(248), c)}{P(ongles, ROSE)}</g><g transform="translate(270 0)">{mot(c, ROSE)}</g>')
def icone(nom, rx, corps): ecrire(nom, "0 0 256 256", f'<clipPath id="c"><rect width="256" height="256" rx="{rx}"/></clipPath><g clip-path="url(#c)"><rect width="256" height="256" fill="{ROSE}"/>{corps}</g>')
icone("icone.svg", 56, f'<g transform="translate(.16 26) scale(.94)">{P(pied(300), CLAIR)}{P(ongles, ROSE)}</g>')
# 16 a 24 px : on se rapproche, un seul ongle reste
GROS = [(20, 72, 44, 132), (106, 44, 40, 128), (164, 60, 56, 0)]
icone("icone_petite.svg", 48, f'<g transform="translate(4 -34) scale(1.6)">{P(rangee(GROS, 220) + "V220Z", CLAIR)}{P(ongle(20, 72, 44), ROSE)}</g>')

# --- dessins du tiroir en jeu (blancs : le mod les teinte) ---
PEAU, OMBRE = "#8C6A5E", "#6E5148"
G = 'transform="translate(66 4) scale(.92)"'
def jeu(nom, corps, vb="0 0 384 384"): ecrire(f"jeu/{nom}.svg", vb, corps)
def reflet(x, w, t): return f'<rect x="{f(x+w*.29)}" y="{f(t+w*.3)}" width="{f(max(3, w*.09))}" height="{f(w*.42)}" rx="{f(max(1.5, w*.045))}" fill="#fff" opacity=".55"/>'
jeu("foot", f'<g {G}>{P(rangee(ORTEILS, 200) + "V214C252 262 226 292 214 330C208 352 206 380 206 420H76C78 380 74 350 62 318C44 276 20 246 20 200Z", PEAU)}<path fill="none" stroke="{OMBRE}" stroke-width="5" stroke-linecap="round" d="M84 238C98 262 106 286 108 312M196 236C188 260 182 282 180 306"/></g>')
jeu("foot_nails", f'<g {G}>{P(ongles, "#fff")}</g>')
jeu("foot_shine", f'<g {G}>{"".join(reflet(x, w, t) for x, w, t, _ in ORTEILS)}</g>')
perles = "".join(f'<circle cx="{f(66+152*u)}" cy="{f(322+34*math.sin(math.pi*u))}" r="5.6" fill="#fff"/>' for u in (i / 14 for i in range(15)))
jeu("chain", f'<g {G}>{perles}<path fill="#fff" d="M142 392L124.5 374.5A11 11 0 0 1 142 362A11 11 0 0 1 159.500 374.500Z"/></g>')
GM = 'transform="translate(74 40) scale(.9)"'
DOIGTS = [(92, 44, 62, 214), (142, 46, 22, 206), (194, 44, 44, 214), (244, 38, 96, 0)]
POUCE, P1 = (70, 48, 150), 'transform="translate(-10 6) rotate(-30 92 300)"'
def om(x, w, t): return ongle(x, w, t, part=.64, haut=1.5, marge=.14)
jeu("hand", f'<g {GM}>{P(rangee(DOIGTS, 420, 1.2) + "V300C282 340 268 370 264 420Z", PEAU)}<g {P1}>{P(orteil(POUCE[0], POUCE[1], 350, POUCE[2]), PEAU)}</g></g>')
jeu("hand_nails", f'<g {GM}>{P("".join(om(x, w, t) for x, w, t, _ in DOIGTS), "#fff")}<g {P1}>{P(om(*POUCE), "#fff")}</g></g>')
jeu("hand_shine", f"<g {GM}>" + "".join(reflet(x, w, t) for x, w, t, _ in DOIGTS) + f'<g {P1}>{reflet(*POUCE)}</g></g>')
jeu("heart", P("M24 42L6.6 24.6A11.3 11.3 0 0 1 24 10.4A11.3 11.3 0 0 1 41.4 24.6Z", "#fff"), "0 0 48 48")
print("ok, mot large de", W)
