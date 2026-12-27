"""Step 0: Exact audio & beat-grid analysis for Velvet Dusk (music_clean.wav).
Pure numpy + wave, zero external DSP dependencies. Outputs detailed diagnostic report + beat_map.json.
"""
import json, math, os, wave
import numpy as np

AUDIO_PATH = r"d:\Kiffeur\launch-film\audio\music_clean.wav"
OUT_JSON = r"d:\Kiffeur\launch-film\audio\beat_map.json"
FPS = 60

with wave.open(AUDIO_PATH, "rb") as w:
    sr = w.getframerate()
    ch = w.getnchannels()
    sw = w.getsampwidth()
    nframes = w.getnframes()
    raw = w.readframes(nframes)

x = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
x = x.reshape(-1, ch)
mono = x.mean(axis=1)
dur = nframes / sr
print(f"SR={sr} ch={ch} samples={nframes} dur={dur:.4f}s ({dur*FPS:.1f} frames @ {FPS}fps)")

# Check leading and trailing audible bounds (-50 dBFS, -60 dBFS, -70 dBFS) in 10ms hops (matching look.py)
hop10 = int(sr * 0.01)
rms10 = np.array([
    10.0 * math.log10(max(float(np.mean(mono[i:i+hop10]**2)), 1e-12))
    for i in range(0, len(mono) - hop10 + 1, hop10)
])
for thresh in (-45.0, -50.0, -55.0, -60.0, -70.0):
    idx = np.where(rms10 >= thresh)[0]
    if len(idx):
        print(f"  Above {thresh:5.1f} dBFS: {idx[0]*0.01:.3f}s .. {(idx[-1]+1)*0.01:.3f}s (tail silence = {dur - (idx[-1]+1)*0.01:.3f}s)")

# STFT with N=2048, hop=256 (5.333ms)
N = 2048
HOP = 256
win = np.hanning(N)
n_hops = (len(mono) - N) // HOP + 1
frames = np.lib.stride_tricks.as_strided(
    mono, shape=(n_hops, N), strides=(mono.strides[0] * HOP, mono.strides[0])
)
spec = np.abs(np.fft.rfft(frames * win, axis=1))
freqs = np.fft.rfftfreq(N, 1.0 / sr)
times = (np.arange(n_hops) * HOP + N / 2) / sr

def band_energy(f_lo, f_hi):
    m = (freqs >= f_lo) & (freqs <= f_hi)
    return np.sqrt(np.mean(spec[:, m]**2, axis=1) + 1e-12)

def band_flux(f_lo, f_hi):
    m = (freqs >= f_lo) & (freqs <= f_hi)
    S = np.log1p(10.0 * spec[:, m])
    d = np.diff(S, axis=0, prepend=S[:1])
    return np.mean(np.maximum(d, 0.0), axis=1)

sub_e = band_energy(25, 85)        # deep sub-bass
kick_e = band_energy(50, 150)      # kick body
lowmid_e = band_energy(150, 500)   # warm Rhodes/pad body
mid_e = band_energy(500, 1800)     # harmonic mids / snare
hi_e = band_energy(1800, 6500)     # crystalline high Rhodes / hats
full_e = band_energy(20, 16000)

full_flux = band_flux(40, 12000)
kick_flux = band_flux(40, 180)
hi_flux = band_flux(1800, 8000)

# Print 1-second summary table
print("\n=== 1-SECOND MULTI-BAND PROFILE ===")
print(f"{'t(s)':>5} | {'dBFS':>6} | {'Sub':>6} | {'Kick':>6} | {'LMid':>6} | {'High':>6} | {'KFlux':>6} | {'HFlux':>6}")
for sec in range(int(math.ceil(dur))):
    m = (times >= sec) & (times < sec + 1)
    if not np.any(m):
        continue
    r_idx = (np.arange(len(rms10)) * 0.01 >= sec) & (np.arange(len(rms10)) * 0.01 < sec + 1)
    db_v = float(np.mean(rms10[r_idx])) if np.any(r_idx) else -99.0
    print(f"{sec:5d} | {db_v:6.1f} | {np.mean(sub_e[m]):6.1f} | {np.mean(kick_e[m]):6.1f} | {np.mean(lowmid_e[m]):6.1f} | {np.mean(hi_e[m]):6.1f} | {np.max(kick_flux[m]):6.3f} | {np.max(hi_flux[m]):6.3f}")

# Estimate BPM via autocorrelation of kick_flux + full_flux during groove section (8s..41s)
g_mask = (times >= 8.0) & (times <= 41.0)
odf = kick_flux[g_mask] + 0.5 * full_flux[g_mask]
odf = odf - np.mean(odf)
ac = np.correlate(odf, odf, mode="full")[len(odf)-1:]
hop_s = HOP / sr
# Search BPM in [90, 150]
bpm_grid = np.linspace(90.0, 150.0, 6001)
best_bpm, best_score = 120.0, -1e9
for bpm in bpm_grid:
    period_hops = (60.0 / bpm) / hop_s
    # Sum harmonics 1, 2, 4 beats
    sc = 0.0
    for mult in (1, 2, 4, 8):
        lag = int(round(period_hops * mult))
        if lag < len(ac):
            sc += ac[lag] / mult
    if sc > best_score:
        best_score = sc
        best_bpm = bpm

# Fine phase alignment of beat grid on groove section
beat_s = 60.0 / best_bpm
phases = np.linspace(0.0, beat_s, 500, endpoint=False)
g_times = times[g_mask]
g_kf = kick_flux[g_mask] + 0.4 * full_flux[g_mask]
best_phase, best_pscore = 0.0, -1e9
for ph in phases:
    # sample odf at beat times ph + k*beat_s
    bt = np.arange(ph, 41.0, beat_s)
    bt = bt[bt >= 8.0]
    idx = np.clip(np.round((bt - g_times[0]) / hop_s).astype(int), 0, len(g_kf) - 1)
    # allow +-1 hop window max
    vals = [np.max(g_kf[max(0, i-2):min(len(g_kf), i+3)]) for i in idx]
    sc = float(np.sum(vals))
    if sc > best_pscore:
        best_pscore = sc
        best_phase = ph

print(f"\n=== TEMPO & PHASE ===")
print(f"Estimated BPM = {best_bpm:.3f} (beat = {beat_s:.5f}s = {beat_s*FPS:.3f}f @60fps), phase0 = {best_phase:.4f}s")

# Inspect fine-grained transients around each expected landmark
def inspect_window(name, t0, t1, step=0.10):
    print(f"\n=== WINDOW: {name} ({t0:.2f}s .. {t1:.2f}s) ===")
    t = t0
    while t <= t1 + 1e-6:
        m = (times >= t) & (times < t + step)
        if np.any(m):
            i_pk = np.where(m)[0][np.argmax(full_flux[m])]
            print(f"  t={t:6.2f}s (f={int(round(t*FPS)):4d}) | sub={np.mean(sub_e[m]):6.1f} kick={np.mean(kick_e[m]):6.1f} lmid={np.mean(lowmid_e[m]):6.1f} hi={np.mean(hi_e[m]):6.2f} | kflux_pk={np.max(kick_flux[m]):.3f} fflux_pk={np.max(full_flux[m]):.3f} @{times[i_pk]:.3f}s")
        t += step

inspect_window("T_DROP & T_GROOVE", 4.0, 10.5, 0.20)
inspect_window("T_MACRO", 16.0, 21.0, 0.25)
inspect_window("T_PEAK", 28.0, 33.5, 0.25)
inspect_window("T_VELVET / BREATH", 39.5, 45.0, 0.20)
inspect_window("T_CHORD & TAIL", 49.0, dur, 0.25)

# List strongest kick/full onsets near every beat from 0..56s
beats = []
k = 0
while True:
    bt = best_phase + k * beat_s
    if bt > dur:
        break
    # Find local flux peak within +-50ms
    m = (times >= bt - 0.05) & (times <= bt + 0.05)
    if np.any(m):
        idxs = np.where(m)[0]
        pk = idxs[np.argmax(kick_flux[idxs] + 0.5 * full_flux[idxs])]
        beats.append({
            "beat_index": k,
            "grid_t": round(float(bt), 4),
            "grid_frame60": int(round(bt * FPS)),
            "measured_t": round(float(times[pk]), 4),
            "measured_frame60": int(round(times[pk] * FPS)),
            "kick_flux": round(float(kick_flux[pk]), 4),
            "full_flux": round(float(full_flux[pk]), 4),
            "sub_energy": round(float(sub_e[pk]), 2),
            "hi_energy": round(float(hi_e[pk]), 3),
        })
    k += 1

print("\n=== STRONGEST BEATS (every 2 beats or flux peak) ===")
for b in beats:
    if b["beat_index"] % 2 == 0 or b["kick_flux"] > 0.25:
        print(f"  b{b['beat_index']:03d} grid={b['grid_t']:6.3f}s (f{b['grid_frame60']:4d}) meas={b['measured_t']:6.3f}s (f{b['measured_frame60']:4d}) kflux={b['kick_flux']:.3f} fflux={b['full_flux']:.3f} sub={b['sub_energy']:5.1f} hi={b['hi_energy']:.2f}")

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump({
        "source": AUDIO_PATH,
        "sample_rate": sr,
        "channels": ch,
        "duration_s": round(dur, 4),
        "fps": FPS,
        "bpm": round(float(best_bpm), 3),
        "beat_s": round(float(beat_s), 5),
        "phase0_s": round(float(best_phase), 4),
        "beats": beats
    }, f, indent=2)
print(f"\nWrote raw beat analysis to {OUT_JSON}")
