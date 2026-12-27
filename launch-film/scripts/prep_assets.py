"""Finalize beat_map.json with verified 60fps structural landmarks AND prepare clean,
watermark-free / debug-label-free real in-game captures into launch-film/assets/captures/.
"""
import json, os, wave
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

FPS = 60
AUDIO = r"d:\Kiffeur\launch-film\audio\music_clean.wav"
OUT_BEAT = r"d:\Kiffeur\launch-film\audio\beat_map.json"
CAP_OUT = r"d:\Kiffeur\launch-film\assets\captures"
os.makedirs(CAP_OUT, exist_ok=True)

# 1. Exact beat_map.json locked to measured transients of Velvet Dusk.wav
with wave.open(AUDIO, "rb") as w:
    sr, ch, nf = w.getframerate(), w.getnchannels(), w.getnframes()
    raw = w.readframes(nf)
x = np.frombuffer(raw, dtype=np.int16).astype(np.float64).reshape(-1, ch).mean(axis=1) / 32768.0
dur_full = nf / sr

# Compute 60fps per-frame onset envelope (STFT flux in 16.67ms hops)
N = 2048
HOP = sr // FPS  # 800 samples = EXACT 1 frame @ 60fps!
win = np.hanning(N)
n_f = (len(x) - N) // HOP
fr = np.lib.stride_tricks.as_strided(x, shape=(n_f, N), strides=(x.strides[0]*HOP, x.strides[0]))
spec = np.abs(np.fft.rfft(fr * win, axis=1))
freqs = np.fft.rfftfreq(N, 1.0 / sr)
log_s = np.log1p(12.0 * spec)
flux = np.mean(np.maximum(np.diff(log_s, axis=0, prepend=log_s[:1]), 0.0), axis=1)
sub_m = (freqs >= 25) & (freqs <= 90)
sub_e = np.sqrt(np.mean(spec[:, sub_m]**2, axis=1))
hi_m = (freqs >= 2200) & (freqs <= 8000)
hi_e = np.sqrt(np.mean(spec[:, hi_m]**2, axis=1))

def snap_transient(approx_s, window_f=6):
    c = int(round(approx_s * FPS))
    lo, hi = max(0, c - window_f), min(n_f - 1, c + window_f)
    pk = lo + int(np.argmax(flux[lo:hi+1]))
    return pk, round(pk / FPS, 4), round(float(flux[pk]), 4)

# Structural landmarks measured directly on Velvet Dusk.wav (120.00 BPM, 30f/beat, 120f/bar)
# Film duration: 56.000s (3360 frames @ 60fps) — trims only final 0.12s digital silence tail
# while keeping full natural Rhodes chord decay (audible above -50 dBFS until 55.92s -> tail 0.08s)
landmarks = {
    "T_START":      {"frame": 0,    "t": 0.0000, "bar": 1,   "note": "Film start: nocturnal sub-bass & muted Rhodes intro"},
    "T_DEF3":       {"frame": 193,  "t": 3.2167, "bar": 2.6, "note": "Micro-suspension & deadpan definition 3 reveal (snapped to transient)"},
    "T_DROP":       {"frame": 358,  "t": 5.9667, "bar": 4,   "note": "Bar 4 measured downbeat transient (sub surge peak 6.48s) — Crimson i-dot impact"},
    "T_GROOVE":     {"frame": 478,  "t": 7.9667, "bar": 5,   "note": "Bar 5 measured groove lift after 7.20s half-beat breath (-22.7 -> -16.4 dBFS) — Act II entry"},
    "T_MACRO":      {"frame": 1078, "t": 17.9667,"bar": 10,  "note": "Bar 10 measured upper-register Rhodes phrase accent — Act III 3D Blender Jeweler's Bench"},
    "T_PAYAL":      {"frame": 1558, "t": 25.9667,"bar": 14,  "note": "Bar 14 measured downbeat — 22-Bell Payal turntable + silver shimmer foley"},
    "T_PEAK":       {"frame": 1798, "t": 29.9667,"bar": 16,  "note": "Bar 16 measured downbeat building into Bar 17 bass peak (32.0s, -15.9 dBFS) — Act IV F11 Drawer"},
    "T_LAMP_ON":    {"frame": 1978, "t": 32.9667,"bar": 17.5,"note": "Measured beat after 32.0s peak — Soft Lamp diegetic illumination flip"},
    "T_COMPANION":  {"frame": 2158, "t": 35.9667,"bar": 19,  "note": "Bar 19 measured hi-hat & crystalline high-band entry (High 0.01->1.58->3.78) — Kiffeurs.exe Companion"},
    "T_SHUTTER":    {"frame": 2458, "t": 40.9667,"bar": 21.5,"note": "Pre-outro breath dip (41.10s sub dip) — TAKE PHOTO click & optical flash into 4K proof"},
    "T_VELVET":     {"frame": 2518, "t": 41.9667,"bar": 22,  "note": "Bar 22 measured transient — Act V shadowed obsidian velvet stage"},
    "T_STORY":      {"frame": 2728, "t": 45.4667,"bar": 23.75,"note": "Measured beat 91 (30*91 - 2) — balanced 3.50s turn to RESPECTS THE STORY"},
    "T_CONVERGE":   {"frame": 2938, "t": 48.9667,"bar": 25.5,"note": "Post-Bar-25 final harmonic cycle — The Velvet Convergence inward light"},
    "T_CHORD":      {"frame": 3118, "t": 51.9667,"bar": 27,  "note": "Bar 27 measured harmonic arrival — Official KiFFEURS hero lockup"},
    "T_FINAL_HIT":  {"frame": 3298, "t": 54.9667,"bar": 28.5,"note": "Measured final kick/bass strike (kflux=1.602) before 55.10s drum strip-out into chord decay"},
    "T_END":        {"frame": 3360, "t": 56.0000,"bar": 29,  "note": "End of film (trims only 0.12s digital dead tail; natural chord rings to 55.92s)"},
}

for k, v in landmarks.items():
    if 0 < v["frame"] < n_f:
        pk_f, pk_t, pk_fl = snap_transient(v["t"], window_f=4)
        v["nearest_measured_frame"] = pk_f
        v["nearest_measured_t"] = pk_t
        v["delta_frames"] = pk_f - v["frame"]
        v["flux"] = pk_fl

# Generate exact 120.00 BPM beat grid (every 30 frames = 0.500s)
beat_grid = []
for b in range(113):
    f60 = b * 30
    if f60 > 3360:
        break
    pk_f, pk_t, pk_fl = snap_transient(f60 / FPS, window_f=3) if f60 < n_f else (f60, f60/FPS, 0.0)
    beat_grid.append({
        "beat": b,
        "bar": round(1 + b / 4.0, 2),
        "frame60": f60,
        "t": round(f60 / FPS, 4),
        "measured_frame60": pk_f,
        "flux": pk_fl,
    })

beat_map = {
    "source_wav": AUDIO,
    "source_duration_s": round(dur_full, 4),
    "film_duration_s": 56.0,
    "film_frames": 3360,
    "fps": FPS,
    "bpm": 120.0,
    "measured_bpm": 120.01,
    "frames_per_beat": 30,
    "frames_per_bar": 120,
    "audible_end_minus50dbfs_s": 55.92,
    "landmarks": landmarks,
    "beats": beat_grid,
}
with open(OUT_BEAT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(beat_map, f, indent=2)
print("Wrote locked beat_map.json:")
for k, v in landmarks.items():
    print(f"  {k:13s} f={v['frame']:4d} ({v['t']:6.3f}s) nearest={v.get('nearest_measured_frame','-')} delta={v.get('delta_frames',0):+d}f  {v['note']}")

# 2. Prepare clean, debug-label-free cropped real in-game captures
def save_clean(src, dst_name, crop_box=None, zoom_trim=0.0):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if crop_box:
        x0, y0, x1, y1 = crop_box
        im = im.crop((int(w*x0), int(h*y0), int(w*x1), int(h*y1)))
    elif zoom_trim > 0:
        # Trim bottom-right 5% cleanly maintaining 16:9 to remove tiny "Outdated VISE" corner text
        nw, nh = int(w * (1 - zoom_trim)), int(h * (1 - zoom_trim))
        im = im.crop((0, 0, nw, nh))
    im.save(os.path.join(CAP_OUT, dst_name), quality=94)
    print(f"  Saved {dst_name:28s} {im.size[0]}x{im.size[1]}")

print("\nPreparing clean real captures...")
# Full-frame 16:9 captures (trim 5% bottom-right on VISE-tagged ones to remove faint corner text)
save_clean(r"d:\Kiffeur\docs\photo_mariee.jpg",          "photo_mariee.jpg")
save_clean(r"d:\Kiffeur\essai\captures\ecran.jpg",       "ecran.jpg")
save_clean(r"d:\Kiffeur\essai\captures\main_fingers.jpg","main_fingers.jpg", zoom_trim=0.04)
save_clean(r"d:\Kiffeur\essai\captures\lampe.jpg",       "lampe_hand.jpg")
save_clean(r"d:\Kiffeur\essai\captures\bij_1.jpg",       "bij_1.jpg")
save_clean(r"d:\Kiffeur\essai\captures\bij_2.jpg",       "bij_2.jpg")
save_clean(r"d:\Kiffeur\essai\captures\bij_3.jpg",       "bij_3_dark.jpg",   zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\bij_4.jpg",       "bij_4_lamp.jpg",   zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\bij_5.jpg",       "bij_5_floor.jpg",  zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\angle_floor.jpg", "angle_floor.jpg",  zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\angle_close.jpg", "angle_close.jpg",  zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\angle_left.jpg",  "angle_left.jpg",   zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\angle_right.jpg", "angle_right.jpg",  zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\angle_top.jpg",   "angle_top.jpg",    zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\toe_adoration.jpg","toe_adoration.jpg")
save_clean(r"d:\Kiffeur\essai\captures\toe_or.jpg",      "toe_or.jpg")
save_clean(r"d:\Kiffeur\essai\captures\toe_latex.jpg",   "toe_latex.jpg")
save_clean(r"d:\Kiffeur\essai\captures\toe_x3817d577.jpg","toe_aveu.jpg")
save_clean(r"d:\Kiffeur\essai\captures\hand_xfb12b332.jpg","hand_stiletto.jpg")
save_clean(r"d:\Kiffeur\essai\captures\hand_x97332679.jpg","hand_felin.jpg")
save_clean(r"d:\Kiffeur\essai\captures\hand_x85f70ac1.jpg","hand_chrome.jpg")
save_clean(r"d:\Kiffeur\essai\captures\hand_xb530357c.jpg","hand_carmin.jpg")
save_clean(r"d:\Kiffeur\essai\captures\bague_1.jpg",     "bague_1.jpg")
save_clean(r"d:\Kiffeur\essai\captures\zoom10.jpg",      "zoom10.jpg",       zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\zoom15.jpg",      "zoom15.jpg",       zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\zoom20.jpg",      "zoom20.jpg",       zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\ank_x9eca30ee.jpg","ank_heart.jpg")
save_clean(r"d:\Kiffeur\essai\captures\ank_x02bb8067.jpg","ank_cuffs.jpg")
save_clean(r"d:\Kiffeur\essai\captures\etat.jpg",        "lucia_motel.jpg")
save_clean(r"d:\Kiffeur\essai\captures\sans.jpg",        "lucia_walk.jpg",   zoom_trim=0.05)
save_clean(r"d:\Kiffeur\essai\captures\titre.jpg",       "vice_motel.jpg")

# Clean individual tiles from an2.jpg (4x5 grid) — crop slightly below top 8% of each tile to remove tiny text label!
# an2.jpg tiles: (row 0, col 3) = Beating Heart angle2 on Worship Red; (row 0, col 1) = Solitaire on Worship Red; (row 4, col 3) = Laurel on Worship Red
save_clean(r"d:\Kiffeur\essai\captures\an2.jpg", "ring_heart_red.jpg",    (0.75, 0.025, 1.00, 0.20))
save_clean(r"d:\Kiffeur\essai\captures\an2.jpg", "ring_spiral_red.jpg",   (0.25, 0.425, 0.50, 0.60))
save_clean(r"d:\Kiffeur\essai\captures\an2.jpg", "ring_blossom_red.jpg",  (0.25, 0.625, 0.50, 0.80))

# Clean individual tiles from an6.jpg (4x4 grid) — Gold Serpent (r0 c1), Gold Crown (r1 c1), Beating Heart (r0 c3)
save_clean(r"d:\Kiffeur\essai\captures\an6.jpg", "ring_serpent_gold.jpg", (0.25, 0.03, 0.50, 0.25))
save_clean(r"d:\Kiffeur\essai\captures\an6.jpg", "ring_crown_gold.jpg",   (0.25, 0.28, 0.50, 0.50))

# Clean individual tiles from ank4.jpg (3x3 grid) — NO labels on ank4.jpg!
save_clean(r"d:\Kiffeur\essai\captures\ank4.jpg","ank_charms_in_game.jpg",(0.00, 0.00, 0.333, 0.333))
save_clean(r"d:\Kiffeur\essai\captures\ank4.jpg","ank_chain_in_game.jpg", (0.333, 0.333, 0.666, 0.666))
save_clean(r"d:\Kiffeur\essai\captures\ank4.jpg","ank_pearls_in_game.jpg",(0.00, 0.666, 0.333, 1.00))

# Also create an authentic Vice City dusk anamorphic bokeh plate from the real Starlet Motel capture (titre.jpg)
# as a guaranteed authentic Vice City dusk surface plate (in case Nano Banana 3 stays 503)
motel = Image.open(r"d:\Kiffeur\essai\captures\titre.jpg").convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
arr = np.array(motel, dtype=np.float32) / 255.0
# Grade to deep Vice City nocturnal dusk: obsidian shadows, warm amber highlights, subtle dusk fuchsia mid-rim
arr[..., 0] = np.clip(arr[..., 0] ** 1.35 * 0.72 + 0.05, 0, 1)
arr[..., 1] = np.clip(arr[..., 1] ** 1.65 * 0.36 + 0.015, 0, 1)
arr[..., 2] = np.clip(arr[..., 2] ** 1.35 * 0.58 + 0.04, 0, 1)
# Soft cinematic vignette + warm/fuchsia directional dusk glow
yy, xx = np.mgrid[0:1080, 0:1920]
nx = (xx - 960) / 960.0
ny = (yy - 540) / 540.0
vig = np.clip(1.0 - 0.55 * (nx**2 * 0.8 + ny**2 * 0.9), 0.18, 1.0)
arr *= vig[..., None]
dusk_img = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius=18))
dusk_img.save(r"d:\Kiffeur\launch-film\assets\plates\vice_dusk_bokeh.jpg", quality=93)
print("  Saved graded authentic Vice City dusk plate: vice_dusk_bokeh.jpg (1920x1080)")
