"""Musique blague du film : tuba, ukulele, kazoo et une voix qui dit « I love feets, do you? » en quatre humeurs. python outils/musique_pieds.py
4 mesures a 120 BPM = 8 s. Tout est ecrit dans un tampon circulaire : la fin d'un son retombe au debut, donc la boucle est exacte.
Voix : katia_real (OmniVoice), parlee, telle quelle : son/katia_<humeur>.wav, une prise par humeur."""
import os, wave
import numpy as np
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/promo/v1_2_nuit_plage/son/"; FE = 48000; N = 8 * FE; mix = np.zeros((N, 2)); alea = np.random.default_rng(6)
def pose(x, t, vol=1.0, pan=0.0):
    i = (int(round(t * FE)) + np.arange(len(x))) % N; np.add.at(mix, (i, 0), x * vol * min(1, 1 - pan)); np.add.at(mix, (i, 1), x * vol * min(1, 1 + pan))
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def env(n, a=.01, r=.05): e = np.ones(n); a, r = int(a * FE), int(r * FE); e[:a] = np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r); return e
def tuba(n, d=.34, glisse=0):
    t = np.arange(int(d * FE)) / FE; f = hz(n + glisse * (t / d) ** 2); p = 2 * np.pi * np.cumsum(f) / FE
    return np.tanh(2.2 * sum(np.sin(k * p) * a for k, a in ((1, 1), (2, .6), (3, .35), (4, .2), (5, .1))) * np.exp(-2.5 * t)) * env(len(t), .015, .06)
def corde(n, d=.5):
    P = int(FE / hz(n)); b = alea.uniform(-1, 1, P); o = np.empty(int(d * FE))
    for i in range(0, len(o), P): o[i:i + P] = b[: len(o[i:i + P])]; b = .497 * (b + np.roll(b, 1))
    return o * env(len(o), .001, .1)
def kazoo(n, d):
    t = np.arange(int(d * FE)) / FE; p = 2 * np.pi * np.cumsum(hz(n) * (1 + .012 * np.sin(2 * np.pi * 6 * t) - .06 * np.exp(-t * 25))) / FE
    return np.tanh(3 * np.sin(p) + 1.5 * np.sin(2 * p + .5)) * (.75 + .25 * np.sin(5 * p)) * env(len(t), .02, .05)
def bois(f=900): t = np.arange(int(.06 * FE)) / FE; return np.sin(2 * np.pi * f * t) * np.exp(-t * 70)
def clap(): t = np.arange(int(.12 * FE)) / FE; x = np.diff(alea.normal(0, 1, len(t) + 1)); return x * (np.exp(-t * 45) + .6 * np.exp(-np.abs(t - .012) * 300))
def caisse(): t = np.arange(int(.18 * FE)) / FE; return np.sin(2 * np.pi * (50 * t + 5 * (1 - np.exp(-t * 35)))) * np.exp(-t * 18)
def flute(a, b, d): t = np.arange(int(d * FE)) / FE; return np.sin(2 * np.pi * np.cumsum(hz(a + (b - a) * (t / d) ** 1.5) * (1 + .01 * np.sin(2 * np.pi * 7 * t))) / FE) * env(len(t), .03, .05)
def phrase(humeur):
    """La prise, sans retouche de hauteur ni de vitesse, ramenee au meme niveau moyen que les autres."""
    w = wave.open(S + "katia_%s.wav" % humeur); fe = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(0, len(x) - 1, fe / FE), np.arange(len(x)), x); return .16 * x / np.sqrt((x ** 2).mean()) * env(len(x), .005, .02)
if __name__ == "__main__":
    accords = [(36, 43, (60, 64, 67)), (36, 43, (60, 64, 67)), (43, 38, (59, 62, 65)), (36, 43, (60, 64, 67))] # do, do, sol7, do
    for m, (a, b, ac) in enumerate(accords):
        for q in range(4):
            t = m * 2 + q * .5; pose(tuba((a, b)[q // 2]), t, .30) if q % 2 == 0 else [pose(corde(n + 12), t + j * .008, .16, .3) for j, n in enumerate(ac)]
            pose(caisse(), t, .5) if q % 2 == 0 else pose(clap(), t, .10, -.2)
            pose(bois(1100 if q % 2 else 850), t + .25, .14, -.4)
    mix *= .5 # la voix passe devant
    for humeur, t, vol in (("seductrice", 0, 1), ("fachee", 2.25, 1.2), ("calme", 3.9, .95), ("joyeuse", 6, 1.1)): x = phrase(humeur); print(humeur, t, "->", round(t + len(x) / FE, 2)); pose(x, t, vol)
    for m, s in ((0, ((1.5, 79, .12), (1.75, 76, .2))), (1, ((1.5, 72, .12), (1.75, 76, .2))), (2, ((1.5, 77, .12), (1.75, 74, .2)))):
        for t, n, d in s: pose(kazoo(n - 12, d), m * 2 + t, .045, .45)
    pose(flute(72, 91, .42), 7.52, .08, .4); pose(tuba(36, .3, -7), 7.68, .18)
    x = np.tanh(mix * 1.1); x *= .84 / np.abs(x).max()
    w = wave.open(S + "i_love_feets_boucle.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(FE); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
    saut = np.abs(x[0] - x[-1]).max(); print("boucle", N / FE, "s ; saut au raccord", round(float(saut), 4), "; saut moyen", round(float(np.abs(np.diff(x[:, 0])).mean()), 4), "; niveau", round(20 * np.log10(np.sqrt((x ** 2).mean())), 1), "dB")
