"""Synthesize 3 bespoke luxury foley stems (48kHz stereo PCM) synced to beat_map.json,
and master the combined soundtrack via motionmaxxing's official scripts/mix.py to -14.0 LUFS / -2.0 dBTP WAV (<= -1.2 dBTP post-AAC).
"""
import json, math, os, subprocess, sys, wave
import numpy as np

SR = 48000
BASE = r"d:\Kiffeur\launch-film\audio"
SFX_DIR = os.path.join(BASE, "sfx")
os.makedirs(SFX_DIR, exist_ok=True)

with open(os.path.join(BASE, "beat_map.json"), encoding="utf-8") as f:
    bmap = json.load(f)
LM = bmap["landmarks"]

def save_wav(path, stereo):
    peak = np.max(np.abs(stereo)) + 1e-12
    # Normalize each SFX stem to -3.0 dBFS peak (matching motionmaxxing voice.py sfx-norm convention)
    norm = stereo * (10 ** (-3.0 / 20.0) / peak)
    pcm = np.clip(norm * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"Wrote {os.path.basename(path)} ({len(stereo)/SR:.3f}s)")

rng = np.random.default_rng(20261227)

# 1. Wet lacquer drop + luxury crystal nail-polish bottle glass clink (for T_DROP = 5.9667s)
def make_lacquer_clink():
    dur = 0.55
    n = int(SR * dur)
    t = np.arange(n) / SR
    # A) Heavy luxury crystal lacquer bottle resonance (warmer, tighter decay than synthetic chime)
    glass = np.zeros(n)
    modes = [
        (1940.0, 0.44, 0.048),
        (3120.0, 0.36, 0.036),
        (4780.0, 0.24, 0.024),
        (6950.0, 0.14, 0.015),
    ]
    for freq, amp, tau in modes:
        ph = rng.uniform(0, 2 * math.pi)
        glass += amp * np.sin(2 * math.pi * freq * t + ph) * np.exp(-t / tau)
    # Crisp porcelain/glass contact micro-click (1.8ms filtered transient)
    noise = rng.normal(0, 1, n)
    hp_click = np.diff(noise, prepend=0.0) * np.exp(-t / 0.0018)
    # B) Viscous wet lacquer drop plop (smooth 230 -> 690 Hz upward liquid bubble glide)
    drop_env = np.exp(-((t - 0.005) / 0.014) ** 2) * (t >= 0.001)
    drop_f = 230.0 + 460.0 * (1.0 - np.exp(-t / 0.016))
    drop = 0.54 * np.sin(2 * math.pi * np.cumsum(drop_f) / SR) * drop_env
    # C) Velvet low-end impact bloom (56 Hz, tight 95ms)
    sub = 0.52 * np.sin(2 * math.pi * 56.0 * t * np.exp(-t * 1.3)) * np.exp(-t / 0.095) * (1.0 - np.exp(-t / 0.003))
    mono = 0.58 * glass + 0.38 * hp_click + 0.60 * drop + 0.52 * sub
    shift = int(0.00035 * SR)
    L = mono.copy()
    R = np.concatenate([np.zeros(shift), mono[:-shift]]) * 0.94 + 0.06 * glass
    return np.stack([L, R], axis=1)

# 2. Delicate whisper-light sterling-silver 22-bell Payal micro-shimmer (for T_PAYAL = 25.9667s)
# Built from ultra-short metallic micro-impulses (30-65ms) + high-band silver air shimmer,
# avoiding long pure-sine windchime resonances so it sits organically like fine jewelry inside the groove.
def make_payal_shimmer():
    dur = 1.85
    n = int(SR * dur)
    L = np.zeros(n)
    R = np.zeros(n)
    # Two delicate organic sway gestures across the anklet rotation (opening turn + mid-turn sparkle)
    bell_events = [
        # (t0, strength, pan)
        (0.015, 0.55, -0.55), (0.048, 0.80, -0.48), (0.082, 0.95, -0.40),
        (0.118, 0.72, -0.32), (0.158, 0.88, -0.22), (0.205, 0.68, -0.14),
        (0.260, 0.52, -0.05), (0.330, 0.36,  0.02),
        # Second gentle metallic breath as the back bells catch the turn
        (0.680, 0.45,  0.08), (0.725, 0.76,  0.16), (0.772, 0.92,  0.24),
        (0.822, 0.78,  0.32), (0.878, 0.65,  0.40), (0.942, 0.52,  0.48),
        (1.015, 0.40,  0.54), (1.100, 0.28,  0.58),
    ]
    # Miniature hollow silver ghungroo bead partials: high-pitched, very short crisp decay!
    partials = [
        (1.00, 0.70, 0.052),
        (1.63, 0.55, 0.038),
        (2.38, 0.48, 0.028),
        (3.19, 0.34, 0.020),
    ]
    for t0, strength, pan in bell_events:
        i0 = int(t0 * SR)
        rem = min(int(0.28 * SR), n - i0)
        if rem <= 100:
            continue
        t = np.arange(rem) / SR
        # Fine tiny silver beads: 5.4 - 7.6 kHz fundamental with delicate micro-chink noise
        f0 = 5400.0 + rng.uniform(0.0, 2200.0)
        bell = np.zeros(rem)
        for mult, pa, tau in partials:
            f = f0 * mult
            if f < SR * 0.44:
                bell += pa * np.sin(2 * math.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t / tau)
        # Tiny metallic bead-on-silver contact air (2nd-order high-pass white noise burst, 12ms decay)
        nz = rng.normal(0, 1, rem)
        hp2 = np.diff(np.diff(nz, prepend=0.0), prepend=0.0)
        bell += 0.24 * hp2 * np.exp(-t / 0.012)
        # Smooth 1.2ms attack + envelope
        bell *= (1.0 - np.exp(-t / 0.0012)) * strength
        gl = math.cos((pan + 1.0) * math.pi / 4.0)
        gr = math.sin((pan + 1.0) * math.pi / 4.0)
        L[i0:i0 + rem] += bell * gl
        R[i0:i0 + rem] += bell * gr
    # Gentle smooth fade on final 250ms
    fade_n = int(0.25 * SR)
    fade = np.linspace(1.0, 0.0, fade_n) ** 1.6
    L[-fade_n:] *= fade
    R[-fade_n:] *= fade
    return np.stack([L, R], axis=1)

# 3. Crisp mechanical full-frame camera shutter click (for T_SHUTTER = 40.9667s)
def make_shutter_click():
    dur = 0.28
    n = int(SR * dur)
    t = np.arange(n) / SR
    # Curtain 1 (0ms): crisp precision leaf/blade snap
    n1 = rng.normal(0, 1, n)
    # Simple 1-pole high-pass difference for metallic crispness
    hp1 = np.diff(n1, prepend=0.0)
    c1_env = np.exp(-t / 0.0045) * (1.0 - np.exp(-t / 0.0003))
    c1_ring = (0.45 * np.sin(2 * math.pi * 2450.0 * t) + 0.32 * np.sin(2 * math.pi * 5180.0 * t)) * np.exp(-t / 0.009)
    c1_body = 0.65 * np.sin(2 * math.pi * 210.0 * t * np.exp(-t * 12.0)) * np.exp(-t / 0.014)
    stage1 = 0.95 * hp1 * c1_env + 0.42 * c1_ring + 0.55 * c1_body

    # Curtain 2 / mirror settle (36ms later): damped precision mechanical clack
    t2 = np.maximum(0.0, t - 0.036)
    m2 = (t >= 0.036).astype(np.float64)
    n2 = rng.normal(0, 1, n)
    hp2 = np.diff(n2, prepend=0.0)
    c2_env = m2 * np.exp(-t2 / 0.006) * (1.0 - np.exp(-t2 / 0.0005))
    c2_ring = m2 * (0.30 * np.sin(2 * math.pi * 1720.0 * t2) + 0.22 * np.sin(2 * math.pi * 3840.0 * t2)) * np.exp(-t2 / 0.011)
    c2_body = m2 * 0.45 * np.sin(2 * math.pi * 165.0 * t2) * np.exp(-t2 / 0.018)
    stage2 = 0.65 * hp2 * c2_env + 0.30 * c2_ring + 0.40 * c2_body

    mono = stage1 + stage2
    shift = int(0.00025 * SR)
    L = mono.copy()
    R = np.concatenate([np.zeros(shift), mono[:-shift]]) * 0.96 + 0.04 * stage1
    return np.stack([L, R], axis=1)

p_clink   = os.path.join(SFX_DIR, "foley_lacquer_clink.wav")
p_payal   = os.path.join(SFX_DIR, "foley_payal_shimmer.wav")
p_shutter = os.path.join(SFX_DIR, "foley_shutter_click.wav")
save_wav(p_clink,   make_lacquer_clink())
save_wav(p_payal,   make_payal_shimmer())
save_wav(p_shutter, make_shutter_click())

# Pre-shape gentle luxury ducking pockets (-4.5 dB for ~160ms right around the 2 impact hits
# + -3.0 dB shimmer breath during Payal spin) on music_clean.wav -> music_shaped.wav
# so foley sits inside the mix like a luxury commercial while preserving natural dynamics & tail!
with wave.open(os.path.join(BASE, "music_clean.wav"), "rb") as w:
    m_sr, m_ch, m_nf = w.getframerate(), w.getnchannels(), w.getnframes()
    m_raw = w.readframes(m_nf)
music = np.frombuffer(m_raw, dtype=np.int16).astype(np.float64).reshape(-1, m_ch) / 32768.0
dur_samples = int(round(56.0 * m_sr))
music = music[:dur_samples]
env = np.ones(dur_samples, dtype=np.float64)

def apply_pocket(t_center, pre_s, hold_s, post_s, db_drop):
    gain_min = 10 ** (-db_drop / 20.0)
    i_a = max(0, int((t_center - pre_s) * m_sr))
    i_b = max(0, int(t_center * m_sr))
    i_c = min(dur_samples, int((t_center + hold_s) * m_sr))
    i_d = min(dur_samples, int((t_center + hold_s + post_s) * m_sr))
    if i_b > i_a:
        u = np.linspace(0, 1, i_b - i_a)
        env[i_a:i_b] = np.minimum(env[i_a:i_b], 1.0 - (1.0 - gain_min) * (0.5 - 0.5 * np.cos(math.pi * u)))
    if i_c > i_b:
        env[i_b:i_c] = np.minimum(env[i_b:i_c], gain_min)
    if i_d > i_c:
        u = np.linspace(0, 1, i_d - i_c)
        env[i_c:i_d] = np.minimum(env[i_c:i_d], gain_min + (1.0 - gain_min) * (0.5 - 0.5 * np.cos(math.pi * u)))

# Subtle controlled ducking right around the 3 foley moments (and a subtle 4dB breath right before T_DROP!)
apply_pocket(LM["T_DROP"]["t"] - 0.04,    0.16, 0.14, 0.24, 4.5)
apply_pocket(LM["T_PAYAL"]["t"] + 0.05,   0.18, 1.25, 0.35, 3.0)
apply_pocket(LM["T_SHUTTER"]["t"] - 0.03, 0.14, 0.16, 0.25, 5.0)

shaped = np.clip(music * env[:, None] * 32767.0, -32768, 32767).astype(np.int16)
p_shaped = os.path.join(BASE, "music_shaped.wav")
with wave.open(p_shaped, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(m_sr)
    w.writeframes(shaped.tobytes())
print(f"Wrote shaped music bed: {p_shaped}")

# Write events.json for motionmaxxing scripts/mix.py
events = [
    {"t": round(LM["T_DROP"]["t"], 4),    "sfx": p_clink,   "gain": -8.5},
    {"t": round(LM["T_PAYAL"]["t"], 4),   "sfx": p_payal,   "gain": -17.5},
    {"t": round(LM["T_SHUTTER"]["t"], 4), "sfx": p_shutter, "gain": -5.5},
]
p_ev = os.path.join(BASE, "sfx_events.json")
with open(p_ev, "w", encoding="utf-8") as f:
    json.dump(events, f, indent=2)

# Run official motionmaxxing scripts/mix.py to master at -14.0 LUFS / <= -1.2 dBTP post-AAC!
mix_script = r"d:\Kiffeur\launch-film\.motionmaxxing\scripts\mix.py"
out_mix = os.path.join(BASE, "mix.wav")
cmd = [
    sys.executable, mix_script,
    "--duration", "56.0",
    "--music", p_shaped,
    "--music-gain", "0.0",
    "--events", p_ev,
    "--lufs", "-14.0",
    "--tp", "-2.0",
    "--out", out_mix,
]
print("Running official mix.py:", " ".join(cmd))
r = subprocess.run(cmd, capture_output=True, text=True)
print(r.stdout)
if r.stderr:
    print(r.stderr)
sys.exit(r.returncode)
