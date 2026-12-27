"""Dessine la main de l'apercu, dans le style du pied du logo. Sorties : marque/jeu/*.svg"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("jeu", exist_ok=True)
C = .5523
f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
def rangee(doigts, bas, bombe=1.2):
    """Des doigts cote a cote : (x, largeur, haut, fond de la fente a droite)."""
    d = f"M{doigts[0][0]} {bas}"
    for i, (x, w, t, creux) in enumerate(doigts):
        r = w / 2; k = r * bombe
        d += f"V{f(t+k)}C{f(x)} {f(t+k-k*C)} {f(x+r-r*C)} {t} {f(x+r)} {t}S{f(x+w)} {f(t+k-k*C)} {f(x+w)} {f(t+k)}"
        if creux: g = doigts[i+1][0] - (x + w); d += f"V{creux}A{f(g/2)} {f(g/2)} 0 0 0 {f(x+w+g)} {creux}"
    return d
def ongle(x, w, t):
    nw = w * .64; nx = x + (w - nw) / 2; ny = t + w * .14; h = nw * 1.5; r = nw / 2; b = nw * .3; k = r * 1.1
    return (f"M{f(nx)} {f(ny+k)}C{f(nx)} {f(ny+k-k*C)} {f(nx+r-r*C)} {f(ny)} {f(nx+r)} {f(ny)}S{f(nx+nw)} {f(ny+k-k*C)} {f(nx+nw)} {f(ny+k)}"
            f"V{f(ny+h-b)}Q{f(nx+nw)} {f(ny+h)} {f(nx+nw-b)} {f(ny+h)}H{f(nx+b)}Q{f(nx)} {f(ny+h)} {f(nx)} {f(ny+h-b)}Z")
DOIGTS = [(92, 44, 62, 214), (142, 46, 22, 206), (194, 44, 44, 214), (244, 38, 96, 0)]
POUCE, P1 = (70, 48, 150), 'transform="translate(-10 6) rotate(-30 92 300)"'
G = '<g transform="translate(74 40) scale(.9)">'
PEAU = '<linearGradient id="p" x1="0" x2="1"><stop offset="0" stop-color="#C98D62"/><stop offset=".35" stop-color="#DDAA80"/><stop offset=".75" stop-color="#C98B63"/><stop offset="1" stop-color="#AD6C48"/></linearGradient>'
VERNIS = '<linearGradient id="v" x1="0" x2="1"><stop offset="0" stop-color="#E4E4E4"/><stop offset=".3" stop-color="#fff"/><stop offset="1" stop-color="#B9B9B9"/></linearGradient>'
def ecrire(nom, corps, vb="0 0 384 384"): open(f"jeu/{nom}.svg", "w", encoding="utf-8", newline="\n").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><defs>{PEAU}{VERNIS}</defs>{corps}</svg>\n')
def P(d, c, r=""): return f'<path fill="{c}"{r} d="{d}"/>'
def reflet(x, w, t): return f'<rect x="{f(x+w*.27)}" y="{f(t+w*.3)}" width="{f(w*.11)}" height="{f(w*.5)}" rx="{f(w*.05)}" fill="#fff" opacity=".5"/>'
BORD = ' stroke="#A3633F" stroke-width="3"'
pouce = rangee([(*POUCE, 0)], 350) + "V350Z"
ecrire("hand", f'{G}<g {P1}>{P(pouce, "url(#p)", BORD)}</g>{P(rangee(DOIGTS, 420) + "V300C282 340 268 370 264 420Z", "url(#p)", BORD)}'
       f'<path fill="none" stroke="#A3633F" stroke-width="4" stroke-linecap="round" opacity=".55" d="M112 236C116 262 124 282 138 298M164 232V262M216 238C214 256 208 270 200 280"/></g>')
ecrire("hand_nails", f'{G}{P("".join(ongle(x, w, t) for x, w, t, _ in DOIGTS), "url(#v)")}<g {P1}>{P(ongle(*POUCE), "url(#v)")}</g></g>')
ecrire("hand_shine", G + "".join(reflet(x, w, t) for x, w, t, _ in DOIGTS) + f'<g {P1}>{reflet(*POUCE)}</g></g>')
ecrire("heart", P("M24 42L6.6 24.6A11.3 11.3 0 0 1 24 10.4A11.3 11.3 0 0 1 41.4 24.6Z", "#fff"), "0 0 48 48")
