#!/usr/bin/env python3
"""Générateur des textures HD des pieds de Lucia (.dgtex pour vise-textures.asi).

Lit les textures d'origine et le maillage pieds de Lucia (feet_fr1_000_nude_cull+hi.#dd)
en lecture seule depuis le dossier du jeu, applique des détails anatomiques haute précision
(plis plantaires, voûte, talon, coussinets d'orteils, tendons, cuticules, rugosité/AO 1024x1024,
poussière/sable/saleté réaliste basée sur la géométrie 3D de contact), et écrit les packs .dgtex
dans mod/kiffeurs/textures/<preset>/ (hors Git, comme mod/kiffeurs/stream/).

Usage :
  python outils/pieds_textures.py --game "E:\\vodkaGTA\\gamu\\game" --out mod/kiffeurs/textures --tmp F:\\kiffeur_tmp
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import shutil
import struct
import subprocess
import sys
import tempfile
import time

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
VISE_TEX = ROOT / "_ref/vise/scripts/stream-texture"
if str(VISE_TEX) not in sys.path:
    sys.path.insert(0, str(VISE_TEX))

import dgtex  # noqa: E402
import ttpf  # noqa: E402

# Verified GTA VI 1.0.2.1 texture keys for Lucia's feet item 0x07D27AF3 (kit 0x3A30A5F3 -> 0xEE5BA3E6)
LUCIA_TEXTURES = {
    "albedo": {
        "key": 0x684784BDAAF9DD3C,
        "pool": r"data\ttdb\peds\ttdb_peds_0_3.ttpf",
        "normal_map": False,
        "desc": "Lucia exclusive legs+feet diffuse (BC7_UNORM_SRGB 512x1024)",
    },
    "normal": {
        "key": 0x5091E86DE6196BC3,
        "pool": r"data\ttdb\peds\ttdb_peds_3_3.ttpf",
        "normal_map": True,
        "desc": "Female feet base tangent normal (BC7_UNORM 512x1024)",
    },
    "material": {
        "key": 0x9BAF566E90F2368A,
        "pool": r"data\ttdb\peds\ttdb_peds_2_3.ttpf",
        "normal_map": False,
        "desc": "Female feet PBR metallic/roughness/AO (BC7_UNORM 1024x1024)",
    },
    "detail_normal": {
        "key": 0xB7A892D94937FDF0,
        "pool": r"data\ttdb\peds\ttdb_peds_0_3.ttpf",
        "normal_map": True,
        "desc": "Female feet micro-detail normal (BC5_UNORM 512x1024)",
    },
}

PRESETS = ("clean", "deep", "sand", "dirty")

PRESET_META = {
    "clean": {
        "id": "clean",
        "fr": "Studio Propre",
        "en": "Clean Studio",
        "crease_strength": 0.42,
        "normal_boost": 0.55,
        "detail_boost": 0.48,
        "blush_strength": 1.05,
        "sole_lift": 0.50,
        "roughness_sheen": -0.11,
        "ao_strength": 0.68,
        "sand": 0.0,
        "dirt": 0.0,
    },
    "deep": {
        "id": "deep",
        "fr": "Ultra Détail",
        "en": "Ultra Detail",
        "crease_strength": 0.92,
        "normal_boost": 1.05,
        "detail_boost": 0.92,
        "blush_strength": 1.32,
        "sole_lift": 0.58,
        "roughness_sheen": -0.15,
        "ao_strength": 1.15,
        "sand": 0.0,
        "dirt": 0.0,
    },
    "sand": {
        "id": "sand",
        "fr": "Plage Sablée",
        "en": "Sandy Beach",
        "crease_strength": 0.52,
        "normal_boost": 0.65,
        "detail_boost": 0.58,
        "blush_strength": 0.95,
        "sole_lift": 0.44,
        "roughness_sheen": -0.04,
        "ao_strength": 0.78,
        "sand": 0.92,
        "dirt": 0.08,
    },
    "dirty": {
        "id": "dirty",
        "fr": "Pieds Sales",
        "en": "Dirty Soles",
        "crease_strength": 0.62,
        "normal_boost": 0.68,
        "detail_boost": 0.62,
        "blush_strength": 0.72,
        "sole_lift": 0.28,
        "roughness_sheen": 0.03,
        "ao_strength": 0.96,
        "sand": 0.0,
        "dirt": 0.92,
    },
}


# ---- Deterministic multi-octave smooth value noise (pure NumPy, zero external deps) ----------------

def _hash2(ix: np.ndarray, iy: np.ndarray, seed: int) -> np.ndarray:
    with np.errstate(over="ignore"):
        n = (ix.astype(np.uint32) * np.uint32(374761393)
             + iy.astype(np.uint32) * np.uint32(668265263)
             + np.uint32((seed * 1442695041) & 0xFFFFFFFF))
        n = (n ^ (n >> np.uint32(13))) * np.uint32(1274126177)
        n = n ^ (n >> np.uint32(16))
    return (n.astype(np.float32) / np.float32(4294967295.0))


def value_noise(x: np.ndarray, y: np.ndarray, seed: int = 1) -> np.ndarray:
    ix = np.floor(x).astype(np.int32)
    iy = np.floor(y).astype(np.int32)
    fx = x - ix
    fy = y - iy
    ux = fx * fx * (3.0 - 2.0 * fx)
    uy = fy * fy * (3.0 - 2.0 * fy)
    a = _hash2(ix, iy, seed)
    b = _hash2(ix + 1, iy, seed)
    c = _hash2(ix, iy + 1, seed)
    d = _hash2(ix + 1, iy + 1, seed)
    return a * (1 - ux) * (1 - uy) + b * ux * (1 - uy) + c * (1 - ux) * uy + d * ux * uy


def fbm(x: np.ndarray, y: np.ndarray, octaves: int = 4, seed: int = 1) -> np.ndarray:
    acc = np.zeros_like(x, dtype=np.float32)
    amp = 0.5
    freq = 1.0
    norm = 0.0
    for o in range(octaves):
        acc += amp * value_noise(x * freq, y * freq, seed + o * 31)
        norm += amp
        amp *= 0.5
        freq *= 2.03
    return acc / max(norm, 1e-6)


def smoothstep(edge0: float, edge1: float, x: np.ndarray) -> np.ndarray:
    t = np.clip((x - edge0) / (edge1 - edge0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def gaussian_blur_np(arr: np.ndarray, radius: float) -> np.ndarray:
    if radius <= 0.1:
        return arr
    mn, mx = float(arr.min()), float(arr.max())
    if mx - mn < 1e-8:
        return arr.copy()
    u8 = np.clip((arr - mn) / (mx - mn) * 255.0, 0, 255).astype(np.uint8)
    im = Image.fromarray(u8, mode="L").filter(ImageFilter.GaussianBlur(radius=radius))
    return (np.asarray(im, dtype=np.float32) / 255.0) * (mx - mn) + mn


# ---- Exact 3D mesh -> UV anatomical rasterizer ----------------------------------------------------

def compute_smooth_normals(pos: np.ndarray, tris: np.ndarray) -> np.ndarray:
    """Compute area-weighted smooth vertex normals welded across coincident UV-seam positions."""
    v0, v1, v2 = pos[tris[:, 0]], pos[tris[:, 1]], pos[tris[:, 2]]
    fn = np.cross(v1 - v0, v2 - v0)
    raw_vn = np.zeros_like(pos, dtype=np.float64)
    np.add.at(raw_vn, tris[:, 0], fn)
    np.add.at(raw_vn, tris[:, 1], fn)
    np.add.at(raw_vn, tris[:, 2], fn)
    keys = np.round(pos * 10000.0).astype(np.int64)
    _, inv = np.unique(keys, axis=0, return_inverse=True)
    welded = np.zeros((inv.max() + 1, 3), dtype=np.float64)
    np.add.at(welded, inv, raw_vn)
    vn = welded[inv]
    lens = np.linalg.norm(vn, axis=-1, keepdims=True)
    vn = np.where(lens > 1e-9, vn / np.maximum(lens, 1e-9), np.array([0.0, 0.0, 1.0]))
    return vn.astype(np.float32)


def load_glb_mesh(glb_path: pathlib.Path) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    data = glb_path.read_bytes()
    clen, _ = struct.unpack_from("<II", data, 12)
    j = json.loads(data[20:20 + clen])
    bin_data = data[20 + clen + 8:]

    def read_acc(idx: int) -> np.ndarray:
        acc = j["accessors"][idx]
        bv = j["bufferViews"][acc["bufferView"]]
        off = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
        comp = {5120: "b", 5121: "B", 5122: "h", 5123: "H", 5125: "I", 5126: "f"}[acc["componentType"]]
        nel = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[acc["type"]]
        stride = bv.get("byteStride", struct.calcsize("<" + comp * nel))
        arr = np.empty((acc["count"], nel), dtype=np.float32 if comp == "f" else np.int64)
        fmt = "<" + comp * nel
        for k in range(acc["count"]):
            arr[k] = struct.unpack_from(fmt, bin_data, off + k * stride)
        return arr[:, 0] if nel == 1 else arr

    prim = j["meshes"][0]["primitives"][0]
    pos = read_acc(prim["attributes"]["POSITION"]).astype(np.float32)
    uv = read_acc(prim["attributes"]["TEXCOORD_0"]).astype(np.float32)
    tris = read_acc(prim["indices"]).astype(np.int32).reshape(-1, 3)
    nrm = compute_smooth_normals(pos, tris)
    return pos, nrm, uv, tris


def rasterize_uv_attributes(
    pos: np.ndarray,
    nrm: np.ndarray,
    uv: np.ndarray,
    tris: np.ndarray,
    w: int,
    h: int,
) -> dict[str, np.ndarray]:
    """Rasterize 3D vertex attributes (pos xyz, normal xyz) directly into a (h, w) UV atlas,
    with 4-pixel seam dilation so mipmaps never bleed stock borders."""
    px = np.zeros((h, w), dtype=np.float32)
    py = np.zeros((h, w), dtype=np.float32)
    pz = np.zeros((h, w), dtype=np.float32)
    nx = np.zeros((h, w), dtype=np.float32)
    ny = np.zeros((h, w), dtype=np.float32)
    nz = np.zeros((h, w), dtype=np.float32)
    cov = np.zeros((h, w), dtype=np.float32)

    uv_px = np.empty_like(uv)
    uv_px[:, 0] = uv[:, 0] * w
    uv_px[:, 1] = uv[:, 1] * h

    for tri in tris:
        p0, p1, p2 = pos[tri]
        # Skip upper leg triangles (above shin/ankle) for speed & strict locality
        if min(p0[2], p1[2], p2[2]) > -0.78:
            continue
        # Skip corner toenail-plate UV islands (u in [0..0.078] or [0.922..1], v > 0.946, at toe tips py < -0.06)
        uvt = uv[tri]
        if max(p0[1], p1[1], p2[1]) < -0.06 and uvt[:, 1].min() > 0.945 and (uvt[:, 0].max() < 0.078 or uvt[:, 0].min() > 0.922):
            continue
        u0, u1, u2 = uv_px[tri]
        x0 = max(0, int(math.floor(min(u0[0], u1[0], u2[0]))))
        x1 = min(w - 1, int(math.ceil(max(u0[0], u1[0], u2[0]))))
        y0 = max(0, int(math.floor(min(u0[1], u1[1], u2[1]))))
        y1 = min(h - 1, int(math.ceil(max(u0[1], u1[1], u2[1]))))
        if x1 < x0 or y1 < y0:
            continue

        denom = (u1[1] - u2[1]) * (u0[0] - u2[0]) + (u2[0] - u1[0]) * (u0[1] - u2[1])
        if abs(denom) < 1e-6:
            continue

        xs = np.arange(x0, x1 + 1, dtype=np.float32) + 0.5
        ys = np.arange(y0, y1 + 1, dtype=np.float32) + 0.5
        gx, gy = np.meshgrid(xs, ys)
        w0 = ((u1[1] - u2[1]) * (gx - u2[0]) + (u2[0] - u1[0]) * (gy - u2[1])) / denom
        w1 = ((u2[1] - u0[1]) * (gx - u2[0]) + (u0[0] - u2[0]) * (gy - u2[1])) / denom
        w2 = 1.0 - w0 - w1
        inside = (w0 >= -1e-3) & (w1 >= -1e-3) & (w2 >= -1e-3)
        if not np.any(inside):
            continue

        n0, n1, n2 = nrm[tri]
        sl = (slice(y0, y1 + 1), slice(x0, x1 + 1))
        px[sl][inside] = w0[inside] * p0[0] + w1[inside] * p1[0] + w2[inside] * p2[0]
        py[sl][inside] = w0[inside] * p0[1] + w1[inside] * p1[1] + w2[inside] * p2[1]
        pz[sl][inside] = w0[inside] * p0[2] + w1[inside] * p1[2] + w2[inside] * p2[2]
        nx[sl][inside] = w0[inside] * n0[0] + w1[inside] * n1[0] + w2[inside] * n2[0]
        ny[sl][inside] = w0[inside] * n0[1] + w1[inside] * n1[1] + w2[inside] * n2[1]
        nz[sl][inside] = w0[inside] * n0[2] + w1[inside] * n1[2] + w2[inside] * n2[2]
        cov[sl][inside] = 1.0

    # Dilate 4 px outside UV islands so mip sampling never catches stale border texels
    fields = {"px": px, "py": py, "pz": pz, "nx": nx, "ny": ny, "nz": nz}
    dil_cov = cov.copy()
    for _ in range(4):
        empty = dil_cov < 0.5
        if not np.any(empty):
            break
        acc_c = np.zeros_like(dil_cov)
        acc_f = {k: np.zeros_like(v) for k, v in fields.items()}
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            sc = np.roll(np.roll(dil_cov, dy, axis=0), dx, axis=1)
            acc_c += sc
            for k, v in fields.items():
                acc_f[k] += np.roll(np.roll(v, dy, axis=0), dx, axis=1) * sc
        fill = empty & (acc_c > 0.5)
        for k in fields:
            fields[k][fill] = acc_f[k][fill] / acc_c[fill]
        dil_cov[fill] = 1.0

    fields["cov"] = cov
    fields["dil_cov"] = dil_cov
    return fields


# ---- Anatomical foot detail synthesis (guided by creator-style macro sole & foot references) ------

def compute_anatomical_fields(attrs: dict[str, np.ndarray], w: int, h: int) -> dict[str, np.ndarray]:
    """Build pixel-exact anatomical masks, crease heightfields, capillary blush zones,
    and 3D ground-contact grime/sand fields in UV space."""
    px = attrs["px"]
    py = attrs["py"]
    pz = attrs["pz"]
    nz = attrs["nz"]
    cov = attrs["dil_cov"]

    # Symmetry across left & right feet: abs_x is medial (~0.115) -> lateral (~0.205)
    abs_x = np.abs(px)
    # Normalize foot coordinates in real meters:
    # py: heel back (+0.102) -> arch (+0.005) -> ball (-0.060) -> toe base (-0.095) -> toe tips (-0.159)
    # medial_t: 0.0 at inner medial edge (big toe / medial arch), 1.0 at outer lateral edge (pinky / outer heel)
    medial_t = np.clip((abs_x - 0.112) / (0.205 - 0.112), 0.0, 1.0)
    # heel_to_toe: 0.0 at heel back (+0.102), 1.0 at toe tips (-0.159)
    ht = np.clip((0.102 - py) / (0.102 - (-0.159)), 0.0, 1.0)
    # Elevation above ground plane (ground is pz ~ -1.006m)
    z_elev = np.clip(pz - (-1.006), 0.0, 0.20)

    # STRICT ankle safety feather: zero above pz = -0.855m so shins/knees/thighs/freckles stay 100% stock!
    # Exclude ONLY the exact tiny corner toenail-plate UV boxes (u < 0.076 or u > 0.924, v > 0.946),
    # softly feathered so there is NEVER a square notch sliced into the heel skin!
    u_grid = np.broadcast_to((np.arange(w, dtype=np.float32) + 0.5) / w, (h, w))
    v_grid = np.broadcast_to(((np.arange(h, dtype=np.float32) + 0.5) / h)[:, None], (h, w))
    nail_box_l = smoothstep(0.080, 0.073, u_grid) * smoothstep(0.944, 0.952, v_grid)
    nail_box_r = smoothstep(0.920, 0.927, u_grid) * smoothstep(0.944, 0.952, v_grid)
    corner_keep = 1.0 - np.clip(nail_box_l + nail_box_r, 0.0, 1.0)
    toenail_plate_mask = cov * np.clip(nail_box_l + nail_box_r, 0.0, 1.0) * smoothstep(-0.04, -0.06, py)
    foot_mask = cov * smoothstep(-0.855, -0.905, pz) * smoothstep(0.77, 0.815, v_grid) * corner_keep

    # Distinct anatomical regions from 3D normal & height
    sole_island = ((u_grid < 0.248) | (u_grid > 0.752)) & (v_grid > 0.835)
    sole_mask = foot_mask * smoothstep(-0.10, -0.50, nz) * sole_island.astype(np.float32)
    sole_rim = foot_mask * smoothstep(0.20, -0.20, nz) * (1.0 - smoothstep(-0.20, -0.60, nz)) * smoothstep(0.055, 0.012, z_elev)
    dorsum_mask = foot_mask * smoothstep(-0.08, 0.35, nz) * (~sole_island).astype(np.float32)

    # Sub-zones of the sole (in real 3D foot meters!)
    heel_mask = sole_mask * smoothstep(0.34, 0.14, ht)
    arch_mask = sole_mask * smoothstep(0.16, 0.31, ht) * smoothstep(0.66, 0.48, ht)
    medial_arch_mask = arch_mask * smoothstep(0.86, 0.14, medial_t)
    ball_mask = sole_mask * smoothstep(0.45, 0.59, ht) * smoothstep(0.81, 0.69, ht)
    toe_sole_mask = sole_mask * smoothstep(0.71, 0.81, ht)

    # Sub-zones of the dorsum
    instep_mask = dorsum_mask * smoothstep(0.25, 0.45, ht) * smoothstep(0.80, 0.64, ht)
    dors_toes_mask = dorsum_mask * smoothstep(0.67, 0.76, ht)
    nail_zone_mask = dorsum_mask * smoothstep(0.85, 0.92, ht) * smoothstep(0.30, 0.65, nz)

    # ---- 1. Sculpted Macro & Micro Heightfield (millimeter-scale plantar + dorsal anatomy) ----
    # Coordinate frame in centimeters on the foot (continuous & symmetric across L/R!)
    fx_cm = (abs_x - 0.112) * 100.0  # 0..9.3 cm medial -> lateral
    fy_cm = (0.102 - py) * 100.0     # 0..26.1 cm heel -> toe tip

    # Organic domain warp so NO crease looks synthetic/geometric
    w1 = fbm(fx_cm * 0.45, fy_cm * 0.45, octaves=3, seed=17) - 0.5
    w2 = fbm(fx_cm * 0.95 + 7.3, fy_cm * 0.95 + 2.1, octaves=3, seed=43) - 0.5
    wx = fx_cm + w1 * 1.10 + w2 * 0.38
    wy = fy_cm + w2 * 1.20 + w1 * 0.45

    height = np.zeros((h, w), dtype=np.float32)

    # A. Creator-reference medial-arch & inner-heel flowing flexion creases (inspired by Sandal_toes_red.jpg!)
    # Silky, smooth, organic curved transverse-diagonal folds concentrated on the supple medial arch —
    # smooth rounded valleys (never spiky cracks or sandpaper!) leaving heel & ball pads velvety soft.
    arch_phase_1 = wy * 1.65 + 0.24 * np.power(np.maximum(wx, 0.0), 1.12) + 0.75 * (fbm(wx * 0.42, wy * 0.36, 3, seed=101) - 0.5)
    arch_valleys_1 = np.power(0.5 - 0.5 * np.cos(arch_phase_1 * 2.0 * math.pi), 1.35)
    arch_phase_2 = wy * 2.95 - 0.15 * wx + 0.90 * (fbm(wx * 0.72, wy * 0.65, 3, seed=137) - 0.5)
    arch_valleys_2 = np.power(0.5 - 0.5 * np.cos(arch_phase_2 * 2.0 * math.pi), 1.65)
    arch_cluster = smoothstep(0.24, 0.78, fbm(fx_cm * 0.40, fy_cm * 0.34, 3, seed=199))
    arch_creases = (arch_valleys_1 * 0.68 + arch_valleys_2 * 0.32) * (0.48 + 0.52 * arch_cluster)
    # Focused strictly on the supple inner arch & soft lower inner-heel transition (medial_t < 0.72)
    arch_envelope = smoothstep(0.15, 0.30, ht) * smoothstep(0.64, 0.44, ht) * smoothstep(0.76, 0.12, medial_t) * sole_mask
    height -= arch_creases * arch_envelope * 0.78

    # B. Gentle natural curved metatarsal flexion fold (soft skin dimple below ball, feathered laterally — NEVER a hard dark stripe!)
    meta_curve = 17.5 - 0.12 * ((wx - 2.4) ** 2) + 0.48 * w1
    meta_dist = np.abs(fy_cm - meta_curve)
    meta_crease = np.exp(- (meta_dist / 0.52) ** 2) * sole_mask * smoothstep(0.78, 0.22, medial_t) * (0.55 + 0.45 * arch_cluster)
    height -= meta_crease * 0.28

    # C. Delicate curved longitudinal arch line (curves organically from 2nd/3rd toe cleft down into inner arch)
    oblique_x = 1.95 + 0.17 * np.maximum(0.0, fy_cm - 7.5) + 0.36 * w1
    oblique_dist = np.abs(fx_cm - oblique_x)
    oblique_crease = np.exp(- (oblique_dist / 0.42) ** 2) * sole_mask * smoothstep(0.28, 0.44, ht) * smoothstep(0.70, 0.56, ht)
    height -= oblique_crease * 0.32

    # D. Subtle plantar digital sulcus (soft shadowed fold tucked beneath toes — natural curvature, NOT a black bar!)
    sulcus_curve = 20.15 - 0.18 * np.maximum(0.0, fx_cm - 2.0) + 0.22 * w2
    sulcus_dist = np.abs(fy_cm - sulcus_curve)
    sulcus_crease = np.exp(- (sulcus_dist / 0.38) ** 2) * sole_mask * (0.65 + 0.35 * smoothstep(0.95, 0.35, medial_t))
    height -= sulcus_crease * 0.34

    # E. Soft plump toe-pad horizontal flexion folds
    toe_joint_1 = np.exp(- ((fy_cm - (22.2 - 0.20 * fx_cm + 0.14 * w2)) / 0.28) ** 2) * toe_sole_mask
    toe_joint_2 = np.exp(- ((fy_cm - (23.9 - 0.22 * fx_cm + 0.14 * w2)) / 0.26) ** 2) * toe_sole_mask
    height -= (toe_joint_1 * 0.26 + toe_joint_2 * 0.18)

    # F. Smooth, plump heel & metatarsal ball fat cushions (silky skin — minimal micro-wrinkle only at outer rim!)
    heel_cx, heel_cy = 3.5, 3.6
    heel_r = np.sqrt(((fx_cm - heel_cx) / 2.8) ** 2 + ((fy_cm - heel_cy) / 3.4) ** 2)
    heel_dome = smoothstep(1.18, 0.25, heel_r) * heel_mask
    heel_edge_lines = (
        np.power(0.5 - 0.5 * np.cos((wy * 2.1 + wx * 0.7 + w1 * 1.1) * 2.0 * math.pi), 1.5)
        * smoothstep(0.68, 1.05, heel_r) * smoothstep(1.32, 0.95, heel_r) * heel_mask
    )
    height += heel_dome * 0.34 - heel_edge_lines * 0.16

    ball_cx, ball_cy = 3.2, 16.0
    ball_r = np.sqrt(((fx_cm - ball_cx) / 3.4) ** 2 + ((fy_cm - ball_cy) / 2.4) ** 2)
    ball_dome = smoothstep(1.12, 0.20, ball_r) * ball_mask
    ball_fan = np.power(0.5 - 0.5 * np.cos((wy * 2.0 + 0.12 * wx + w1 * 0.9) * 2.0 * math.pi), 1.6) * ball_mask * smoothstep(0.75, 0.20, medial_t) * 0.14
    height += ball_dome * 0.28 - ball_fan

    # G. Ultra-fine velvety skin texture (delicate silky sheen — ZERO sandpaper noise!)
    derm_phase = (wy * 9.5 + 1.8 * np.sin(wx * 0.8) + 1.2 * fbm(wx * 1.2, wy * 1.2, 2, seed=251))
    derm_ridges = (np.sin(derm_phase * math.pi) * 0.5 + 0.5) * 0.018
    skin_pores = (fbm(fx_cm * 5.2, fy_cm * 5.2, 2, seed=311) - 0.5) * 0.020
    height += (derm_ridges + skin_pores) * sole_mask

    # H. Dorsal foot anatomy: sculpted extensor tendons + delicate individual per-toe knuckle folds
    t_fan = np.clip((fy_cm - 8.8) / 10.8, 0.0, 1.0)
    tendons = np.zeros_like(height)
    for tx_top, tx_bot in ((2.3, 1.8), (3.1, 3.3), (3.9, 4.7), (4.7, 6.1)):
        tx = tx_top * (1.0 - t_fan) + tx_bot * t_fan + 0.14 * w1
        tendons += np.exp(- ((fx_cm - tx) / 0.38) ** 2)
    tendons *= instep_mask * smoothstep(0.08, 0.36, t_fan) * smoothstep(0.96, 0.68, t_fan)
    height += tendons * 0.34

    toe_top_only = dors_toes_mask * smoothstep(0.50, 0.76, nz) * (1.0 - nail_zone_mask)
    knuckles = np.zeros_like(height)
    toe_specs = (
        (1.95, 0.62, 22.3, 23.0),
        (3.35, 0.38, 21.8, 23.2),
        (4.65, 0.36, 21.4, 22.7),
        (6.00, 0.35, 21.1, 22.3),
        (7.45, 0.34, 20.8, 21.6),
    )
    for cx_t, hw_t, j1_y, j2_y in toe_specs:
        lobe = np.exp(- ((fx_cm - cx_t) / hw_t) ** 2)
        bend = 0.08 * ((fx_cm - cx_t) / hw_t) ** 2 + 0.06 * w2
        k1 = np.exp(- ((fy_cm - (j1_y - bend)) / 0.16) ** 2)
        k2 = np.exp(- ((fy_cm - (j1_y + 0.42 - bend)) / 0.15) ** 2)
        k3 = np.exp(- ((fy_cm - (j2_y - bend)) / 0.15) ** 2)
        knuckles += lobe * (k1 * 0.34 + k2 * 0.24 + k3 * 0.22)
    knuckles = np.clip(knuckles, 0.0, 0.65) * toe_top_only
    height -= knuckles
    height += skin_pores * 0.45 * dorsum_mask

    # Soft organic skin smoothing so every crease has smooth rounded living-tissue shoulders (never jagged/dry!)
    height = gaussian_blur_np(height, 1.05)

    # Crease depth map (0..1 positive where soft creases/sulcus/knuckles live)
    crease_depth = np.clip(
        arch_creases * arch_envelope * 0.76
        + meta_crease * 0.38
        + oblique_crease * 0.44
        + sulcus_crease * 0.42
        + (toe_joint_1 * 0.34 + toe_joint_2 * 0.24)
        + heel_edge_lines * 0.22
        + ball_fan * 0.28
        + knuckles * 0.55,
        0.0,
        1.0,
    )

    # ---- 2. Capillary Blush & Warm Cushion Maps (guided by Sandal_toes_red.jpg!) ----
    # Rosy-peach subsurface blush: heel perimeter, medial arch border, ball perimeter, toe pads & toe tips
    heel_perim = smoothstep(0.42, 0.86, heel_r) * smoothstep(1.30, 0.90, heel_r) * heel_mask
    ball_perim = smoothstep(0.42, 0.88, ball_r) * smoothstep(1.32, 0.94, ball_r) * ball_mask
    blush_noise = 0.78 + 0.22 * fbm(fx_cm * 0.8, fy_cm * 0.8, 3, seed=401)
    blush_map = np.clip(
        (heel_perim * 0.70 + ball_perim * 0.65 + toe_sole_mask * 0.76 + medial_arch_mask * 0.52 + sole_rim * 0.42) * blush_noise,
        0.0,
        1.0,
    )
    # Soft warm ivory-peach pressure cushions (center of heel & ball apex — healthy skin tone, never yellow!)
    keratin_map = np.clip((heel_dome * 0.62 + ball_dome * 0.68) * (0.82 + 0.18 * fbm(fx_cm * 1.2, fy_cm * 1.2, 2, seed=419)), 0.0, 1.0)

    # ---- 3. 3D Ground-Contact Footprint Grime & Beach Sand Maps ----
    # Real 3D ground contact: pixels within ~9mm of ground (z_elev < 0.009m) bear weight!
    # The elevated medial arch (z_elev ~ 0.015..0.024m) stays naturally CLEANER, like real barefoot footprints!
    contact_3d = smoothstep(0.0145, 0.0032, z_elev) * sole_mask
    lateral_strip = sole_mask * smoothstep(0.42, 0.78, medial_t) * smoothstep(0.75, 0.18, ht)
    grime_noise_macro = fbm(fx_cm * 0.75 + 3.1, fy_cm * 0.75 + 1.9, 4, seed=503)
    grime_noise_micro = fbm(fx_cm * 4.8, fy_cm * 4.8, 3, seed=547)
    grime_cloud = fbm(fx_cm * 0.42 + 8.4, fy_cm * 0.42 + 2.7, 4, seed=521)
    contact_core = np.clip(contact_3d * 0.78 + heel_dome * 0.58 + ball_dome * 0.56 + lateral_strip * 0.45 + toe_sole_mask * 0.52, 0.0, 1.0)
    # Organic barefoot grime: feathered onto lower rim (no harsh pink border outline, no artificial black bar under toes!)
    dirt_mask = np.clip(
        smoothstep(0.20, 0.88, contact_core * 0.72 + grime_noise_macro * 0.38 + grime_cloud * 0.24 - 0.16)
        * (0.58 + 0.42 * grime_noise_micro)
        + crease_depth * sole_mask * 0.42
        + sole_rim * smoothstep(0.24, 0.76, grime_noise_macro) * 0.52
        + dorsum_mask * smoothstep(0.028, 0.006, z_elev) * smoothstep(0.35, 0.80, grime_noise_macro) * 0.26,
        0.0,
        1.0,
    ) * foot_mask

    # Beach sand mask: warm Vice Beach sand clinging to damp heel rim, arch edge, toe sulcus, lateral edge & scattered dorsal specks
    sand_clump = fbm(fx_cm * 1.4 + 11.2, fy_cm * 1.4 + 4.7, 4, seed=613)
    sand_grains = value_noise(fx_cm * 14.0, fy_cm * 14.0, seed=641)
    sand_sparkles = smoothstep(0.65, 0.92, sand_grains)
    sand_zones = np.clip(
        heel_perim * 0.85
        + sole_rim * 0.92
        + sulcus_crease * 0.85
        + toe_sole_mask * 0.68
        + contact_core * 0.54
        + dorsum_mask * smoothstep(0.045, 0.010, z_elev) * 0.58,
        0.0,
        1.0,
    )
    sand_mask = np.clip(
        sand_zones * smoothstep(0.28, 0.72, sand_clump) * (0.58 + 0.72 * sand_sparkles)
        + crease_depth * sole_mask * 0.34 * smoothstep(0.35, 0.75, sand_clump),
        0.0,
        1.0,
    ) * foot_mask

    return {
        "foot_mask": foot_mask,
        "sole_mask": sole_mask,
        "sole_rim": sole_rim,
        "dorsum_mask": dorsum_mask,
        "heel_mask": heel_mask,
        "arch_mask": arch_mask,
        "ball_mask": ball_mask,
        "toe_sole_mask": toe_sole_mask,
        "nail_zone_mask": nail_zone_mask,
        "toenail_plate_mask": toenail_plate_mask,
        "tendons": tendons,
        "height": height,
        "crease_depth": crease_depth,
        "blush_map": blush_map,
        "keratin_map": keratin_map,
        "dirt_mask": dirt_mask,
        "sand_mask": sand_mask,
        "sand_grains": sand_grains,
        "grime_noise_micro": grime_noise_micro,
    }


def height_to_normal(height: np.ndarray, strength: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Compute tangent-space (dx, dy) normal perturbation from scalar heightfield."""
    gx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * 0.5
    gy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * 0.5
    return -gx * strength, -gy * strength


def renormalize_rgb_normal(nx: np.ndarray, ny: np.ndarray, nz: np.ndarray) -> np.ndarray:
    length = np.sqrt(nx * nx + ny * ny + nz * nz)
    length = np.where(length > 1e-6, length, 1.0)
    rgb = np.stack([nx / length, ny / length, nz / length], axis=-1)
    return np.clip(np.round((rgb * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)


# ---- Apply preset to all 4 Lucia textures ---------------------------------------------------------

def synthesize_preset(
    preset_id: str,
    stock_imgs: dict[str, Image.Image],
    fields_512: dict[str, np.ndarray],
    fields_1024: dict[str, np.ndarray],
) -> dict[str, Image.Image]:
    cfg = PRESET_META[preset_id]
    f5 = fields_512
    f10 = fields_1024

    # 1) ALBEDO (512x1024 BC7_UNORM_SRGB — Lucia-exclusive!)
    alb = np.asarray(stock_imgs["albedo"].convert("RGB"), dtype=np.float32) / 255.0
    foot_m = f5["foot_mask"]
    sole_m = f5["sole_mask"]
    dors_m = f5["dorsum_mask"]

    # Local high-pass clarity on stock foot skin (removes blurry muddiness while preserving Lucia's skin tone)
    alb_blur = np.stack([gaussian_blur_np(alb[:, :, c], 2.2) for c in range(3)], axis=-1)
    clarity = (alb - alb_blur) * (0.45 * cfg["normal_boost"])
    alb_out = alb + clarity * foot_m[:, :, None]

    # Clean up dull grey-brown sole wash from stock texture & restore warm luminous plantar skin
    # Calibrated to Lucia's warm Latina skin tone & creator-style studio sole references (Sandal_toes_red.jpg)
    sole_target = np.array([0.78, 0.59, 0.49], dtype=np.float32)  # warm peach-cream plantar skin matching Lucia
    blush_col = np.array([0.86, 0.52, 0.47], dtype=np.float32)    # healthy rosy-coral capillary blush
    keratin_col = np.array([0.83, 0.67, 0.58], dtype=np.float32)  # luminous ivory-peach cushion (never jaundiced!)
    crease_col = np.array([0.44, 0.25, 0.21], dtype=np.float32)   # warm subsurface rose-terracotta crease shadow

    # Blend stock sole toward cleaner luminous base (preserving stock anatomical shading!)
    lum_stock = (0.299 * alb[:, :, 0] + 0.587 * alb[:, :, 1] + 0.114 * alb[:, :, 2])
    lum_ref = np.clip(lum_stock / 0.48, 0.76, 1.16)
    clean_sole = sole_target[None, None, :] * lum_ref[:, :, None]
    lift = cfg["sole_lift"]
    alb_out = alb_out * (1.0 - sole_m[:, :, None] * lift) + clean_sole * (sole_m[:, :, None] * lift)

    # Apply anatomical rosy capillary blush & luminous pressure cushions
    blush_w = np.clip(f5["blush_map"] * 0.36 * cfg["blush_strength"], 0.0, 0.58)
    alb_out = alb_out * (1.0 - blush_w[:, :, None]) + blush_col[None, None, :] * blush_w[:, :, None]

    ker_w = np.clip(f5["keratin_map"] * 0.22, 0.0, 0.34)
    alb_out = alb_out * (1.0 - ker_w[:, :, None]) + keratin_col[None, None, :] * ker_w[:, :, None]

    # Carve crisp crease shading (warm rose-terracotta, NEVER muddy black!) + subtle raised-ridge highlights
    cr_w = np.clip(f5["crease_depth"] * 0.44 * cfg["crease_strength"], 0.0, 0.68)
    alb_out = alb_out * (1.0 - cr_w[:, :, None]) + (alb_out * 0.42 + crease_col[None, None, :] * 0.58) * cr_w[:, :, None]

    # Subtle dorsal polish: warm highlight on extensor tendons + clean cuticle/nail bed tone
    tend_w = np.clip(f5["tendons"] * 0.10 * cfg["normal_boost"], 0.0, 0.16)
    alb_out = alb_out * (1.0 - tend_w[:, :, None]) + np.array([0.82, 0.65, 0.56], dtype=np.float32)[None, None, :] * tend_w[:, :, None]
    nail_w = f5["nail_zone_mask"] * 0.16
    nail_tint = np.array([0.85, 0.65, 0.59], dtype=np.float32)
    alb_out = alb_out * (1.0 - nail_w[:, :, None]) + nail_tint[None, None, :] * nail_w[:, :, None]

    # Apply realistic Vice Beach sand layer if preset uses sand
    if cfg["sand"] > 0.0:
        sm = np.clip(f5["sand_mask"] * cfg["sand"], 0.0, 0.92)
        grain_var = 0.86 + 0.28 * f5["sand_grains"]
        sand_rgb = np.stack([
            0.85 * grain_var,
            0.77 * grain_var,
            0.62 * grain_var,
        ], axis=-1)
        specks = smoothstep(0.88, 0.97, f5["grime_noise_micro"])
        sand_rgb = sand_rgb * (1.0 - specks[:, :, None] * 0.45)
        alb_out = alb_out * (1.0 - sm[:, :, None] * 0.84) + sand_rgb * (sm[:, :, None] * 0.84)

    # Apply realistic barefoot urban grime/silt layer if preset uses dirt
    if cfg["dirt"] > 0.0:
        dm = np.clip(f5["dirt_mask"] * cfg["dirt"], 0.0, 0.90)
        grime_var = 0.68 + 0.46 * f5["grime_noise_micro"]
        dirt_rgb = np.stack([
            0.22 * grime_var,
            0.18 * grime_var,
            0.15 * grime_var,
        ], axis=-1)
        alb_out = alb_out * (1.0 - dm[:, :, None] * 0.80) + dirt_rgb * (dm[:, :, None] * 0.80)

    # Strict blend back to 100% pixel-identical stock outside foot_mask!
    final_alb = alb * (1.0 - foot_m[:, :, None]) + np.clip(alb_out, 0.0, 1.0) * foot_m[:, :, None]
    assert np.isfinite(final_alb).all(), f"{preset_id}: NaN/Inf in albedo"
    albedo_im = Image.fromarray(np.clip(np.round(final_alb * 255.0), 0, 255).astype(np.uint8), mode="RGB")

    # 2) BASE NORMAL MAP (512x1024 BC7_UNORM RGB tangent-space, -dh/du and -dh/dv verified on stock!)
    nrm_u8_stock = np.asarray(stock_imgs["normal"].convert("RGB"), dtype=np.float32)
    nrm_src = nrm_u8_stock / 127.5 - 1.0
    dnx, dny = height_to_normal(f5["height"], strength=2.35 * cfg["normal_boost"])
    if cfg["sand"] > 0.0:
        snx, sny = height_to_normal(f5["sand_grains"] * f5["sand_mask"], strength=1.55 * cfg["sand"])
        dnx += snx
        dny += sny
    if cfg["dirt"] > 0.0:
        gnx, gny = height_to_normal(f5["grime_noise_micro"] * f5["dirt_mask"], strength=0.75 * cfg["dirt"])
        dnx += gnx
        dny += gny

    # Gently sharpen existing normal details on the feet
    nrm_x_blur = gaussian_blur_np(nrm_src[:, :, 0], 1.6)
    nrm_y_blur = gaussian_blur_np(nrm_src[:, :, 1], 1.6)
    boost_x = (nrm_src[:, :, 0] - nrm_x_blur) * 0.30 * cfg["normal_boost"]
    boost_y = (nrm_src[:, :, 1] - nrm_y_blur) * 0.30 * cfg["normal_boost"]

    nx_out = np.clip(nrm_src[:, :, 0] + (boost_x + dnx) * foot_m, -0.78, 0.78)
    ny_out = np.clip(nrm_src[:, :, 1] + (boost_y + dny) * foot_m, -0.78, 0.78)
    nz_out = np.sqrt(np.clip(1.0 - np.clip(nx_out * nx_out + ny_out * ny_out, 0.0, 0.90), 0.10, 1.0))
    nrm_new_u8 = renormalize_rgb_normal(nx_out, ny_out, nz_out).astype(np.float32)
    # Strict pixel-identical stock preservation above ankle (zero drift on thighs/shins!)
    nrm_blend = np.clip(np.round(nrm_u8_stock * (1.0 - foot_m[:, :, None]) + nrm_new_u8 * foot_m[:, :, None]), 0, 255).astype(np.uint8)
    normal_im = Image.fromarray(nrm_blend, mode="RGB")

    # 3) DETAIL NORMAL MAP (512x1024 BC5_UNORM — stock has R,G tangent slopes, B=0)
    det_u8_stock = np.asarray(stock_imgs["detail_normal"].convert("RGB"), dtype=np.float32)
    det_src = det_u8_stock / 127.5 - 1.0
    h_lp = gaussian_blur_np(f5["height"], 2.8)
    h_hp = f5["height"] - h_lp
    ddx, ddy = height_to_normal(h_hp, strength=2.60 * cfg["detail_boost"])
    if cfg["sand"] > 0.0:
        sdx, sdy = height_to_normal(f5["sand_grains"] * f5["sand_mask"], strength=1.90 * cfg["sand"])
        ddx += sdx
        ddy += sdy
    if cfg["dirt"] > 0.0:
        gdx, gdy = height_to_normal(f5["grime_noise_micro"] * f5["dirt_mask"], strength=0.85 * cfg["dirt"])
        ddx += gdx
        ddy += gdy

    det_nx_f = np.clip(det_src[:, :, 0] + ddx * foot_m, -0.82, 0.82)
    det_ny_f = np.clip(det_src[:, :, 1] + ddy * foot_m, -0.82, 0.82)
    det_nz_f = np.sqrt(np.clip(1.0 - np.clip(det_nx_f * det_nx_f + det_ny_f * det_ny_f, 0.0, 0.90), 0.10, 1.0))
    det_new_u8 = renormalize_rgb_normal(det_nx_f, det_ny_f, det_nz_f).astype(np.float32)
    # Keep R/G pixel-identical to stock above ankle while keeping Z valid for normal_map mip renormalization
    det_rg = np.clip(np.round(det_u8_stock[:, :, :2] * (1.0 - foot_m[:, :, None]) + det_new_u8[:, :, :2] * foot_m[:, :, None]), 0, 255)
    # Flatten skin micro-bumps 85% toward neutral (128,128) on vanilla toenail UV islands for crisp mirror ribbons
    tn5 = f5["toenail_plate_mask"][:, :, None]
    det_rg = det_rg * (1.0 - 0.85 * tn5) + 128.0 * (0.85 * tn5)
    det_x = det_rg[:, :, 0] / 127.5 - 1.0
    det_y = det_rg[:, :, 1] / 127.5 - 1.0
    det_z = np.round((np.sqrt(np.clip(1.0 - np.clip(det_x * det_x + det_y * det_y, 0.0, 0.92), 0.08, 1.0)) * 0.5 + 0.5) * 255.0)
    detail_im = Image.fromarray(np.stack([det_rg[:, :, 0], det_rg[:, :, 1], det_z], axis=-1).clip(0, 255).astype(np.uint8), mode="RGB")

    # 4) 1024x1024 PBR MATERIAL MAP (BC7_UNORM: R=metallic(0), G=roughness, B=AO, A=255)
    mat_src = np.asarray(stock_imgs["material"].convert("RGBA"), dtype=np.float32) / 255.0
    m10 = f10["foot_mask"]
    r_ch = mat_src[:, :, 0].copy()
    g_ch = mat_src[:, :, 1].copy()  # Roughness (stock ~0.60 everywhere)
    b_ch = mat_src[:, :, 2].copy()  # AO (stock ~0.99 almost everywhere!)
    a_ch = mat_src[:, :, 3].copy()

    # Sculpt physically realistic skin roughness at full 1024x1024!
    # - Clean silky dorsum & arch: softer satin sheen (~0.45..0.52)
    # - Plump clean toe pads: subtle natural satin (~0.46)
    # - Callused/weight-bearing heel & ball apex: softly matte (~0.62)
    # - Deep creases: slight natural moisture satin dip (-0.06)
    # - Nail beds: glossy (~0.28)
    g_new = g_ch.copy()
    g_new += cfg["roughness_sheen"] * f10["dorsum_mask"]
    g_new += (cfg["roughness_sheen"] - 0.03) * f10["arch_mask"]
    g_new += (cfg["roughness_sheen"] - 0.04) * f10["toe_sole_mask"]
    g_new += 0.05 * f10["keratin_map"]
    g_new -= 0.05 * f10["crease_depth"] * f10["sole_mask"]
    g_new = g_new * (1.0 - f10["nail_zone_mask"] * 0.50) + 0.28 * (f10["nail_zone_mask"] * 0.50)

    # Dry sand & urban street grime are MATTE (roughness 0.80..0.92)!
    if cfg["sand"] > 0.0:
        sm10 = np.clip(f10["sand_mask"] * cfg["sand"], 0.0, 1.0)
        # Matte dry sand with tiny quartz specular glints
        sand_r = 0.84 - 0.35 * smoothstep(0.86, 0.97, f10["sand_grains"])
        g_new = g_new * (1.0 - sm10 * 0.85) + sand_r * (sm10 * 0.85)
    if cfg["dirt"] > 0.0:
        dm10 = np.clip(f10["dirt_mask"] * cfg["dirt"], 0.0, 1.0)
        g_new = g_new * (1.0 - dm10 * 0.90) + 0.88 * (dm10 * 0.90)

    # Sculpt crisp 1024x1024 Micro-AO in B channel (creases, plantar sulcus, inter-toe clefts, knuckles!)
    b_new = b_ch * (1.0 - np.clip(f10["crease_depth"] * 0.34 * cfg["ao_strength"], 0.0, 0.52))
    if cfg["dirt"] > 0.0:
        b_new *= (1.0 - np.clip(f10["dirt_mask"] * 0.22 * cfg["dirt"], 0.0, 0.30))

    g_final = np.clip(g_ch * (1.0 - m10) + np.clip(g_new, 0.18, 0.96) * m10, 0.0, 1.0)
    # Liquid-glass gel roughness (0.032) on vanilla toenail UV islands for crisp RT/SSR reflections (zero skin change)
    tn10 = f10["toenail_plate_mask"]
    g_final = np.clip(g_final * (1.0 - tn10) + 0.032 * tn10, 0.025, 1.0)
    b_final = np.clip(b_ch * (1.0 - m10) + np.clip(b_new, 0.30, 1.0) * m10, 0.0, 1.0)
    mat_rgba = np.stack([r_ch, g_final, b_final, a_ch], axis=-1)
    assert np.isfinite(mat_rgba).all(), f"{preset_id}: NaN/Inf in material"
    material_im = Image.fromarray(np.clip(np.round(mat_rgba * 255.0), 0, 255).astype(np.uint8), mode="RGBA")

    return {
        "albedo": albedo_im,
        "normal": normal_im,
        "material": material_im,
        "detail_normal": detail_im,
    }


# ---- Pure-CPU 3D software PBR preview renderer (ZERO VRAM!) ---------------------------------------

def render_cpu_foot_preview(
    pos: np.ndarray,
    nrm: np.ndarray,
    uv: np.ndarray,
    tris: np.ndarray,
    albedo_im: Image.Image,
    normal_im: Image.Image,
    material_im: Image.Image,
    detail_im: Image.Image,
    view: str = "sole",
    size: int = 512,
) -> Image.Image:
    """Fast pure-NumPy CPU rasterizer rendering Lucia's actual 3D foot mesh with Albedo + Normal + Detail + Roughness/AO."""
    alb = np.asarray(albedo_im.convert("RGB"), dtype=np.float32) / 255.0
    nrm_t = np.asarray(normal_im.convert("RGB"), dtype=np.float32) / 127.5 - 1.0
    det_t = np.asarray(detail_im.convert("RGB"), dtype=np.float32) / 127.5 - 1.0
    mat = np.asarray(material_im.convert("RGBA"), dtype=np.float32) / 255.0
    ah, aw = alb.shape[:2]
    mh, mw = mat.shape[:2]

    # Select foot vertices below ankle (pz < -0.84)
    # Camera setup:
    # - 'sole': crisp studio macro close-up centered on Lucia's left sole (x~+0.158, y~-0.03)
    # - 'dorsum': studio 3/4 close-up showing BOTH feet & toes nicely framed
    if view == "sole":
        cam_pos = np.array([0.115, -0.035, -1.44], dtype=np.float32)
        target = np.array([0.158, -0.025, -0.995], dtype=np.float32)
        up = np.array([0.0, -1.0, 0.0], dtype=np.float32)
        fov = 0.60
        # Raking studio key light brings out plantar creases & skin topography clearly!
        light_dir = np.array([0.72, -0.34, -0.60], dtype=np.float32)
        fill_dir = np.array([-0.52, 0.35, -0.78], dtype=np.float32)
    else:
        cam_pos = np.array([0.16, -0.58, -0.68], dtype=np.float32)
        target = np.array([0.00, -0.04, -0.96], dtype=np.float32)
        up = np.array([0.0, 0.0, 1.0], dtype=np.float32)
        fov = 0.68
        light_dir = np.array([0.55, -0.55, 0.63], dtype=np.float32)
        fill_dir = np.array([-0.55, -0.25, 0.80], dtype=np.float32)

    light_dir /= np.linalg.norm(light_dir)
    fill_dir /= np.linalg.norm(fill_dir)

    fwd = target - cam_pos
    fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, up)
    right /= np.linalg.norm(right)
    cam_up = np.cross(right, fwd)

    # Project all vertices
    rel = pos - cam_pos[None, :]
    cz = rel @ fwd
    cx = rel @ right
    cy = rel @ cam_up
    scale = (size * 0.5) / math.tan(fov * 0.5)
    sx = (cx / np.maximum(cz, 0.05)) * scale + size * 0.5
    sy = (-cy / np.maximum(cz, 0.05)) * scale + size * 0.5

    # Boudoir dark studio background matching charte.md (#16181B -> #231D22 radial glow)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    rr = np.sqrt(((xx / size - 0.5) * 1.6) ** 2 + ((yy / size - 0.5) * 1.6) ** 2)
    bg = np.stack([
        0.135 - 0.055 * np.clip(rr, 0, 1),
        0.115 - 0.042 * np.clip(rr, 0, 1),
        0.130 - 0.045 * np.clip(rr, 0, 1),
    ], axis=-1)
    img = bg.copy()
    zbuf = np.full((size, size), 1e9, dtype=np.float32)

    # Compute per-triangle tangent basis for accurate tangent-space normal mapping!
    for tri in tris:
        p0, p1, p2 = pos[tri]
        if min(p0[2], p1[2], p2[2]) > -0.80:
            continue
        z0, z1, z2 = cz[tri]
        if z0 < 0.05 or z1 < 0.05 or z2 < 0.05:
            continue
        x0s, x1s, x2s = sx[tri]
        y0s, y1s, y2s = sy[tri]
        denom = (y1s - y2s) * (x0s - x2s) + (x2s - x1s) * (y0s - y2s)
        if abs(denom) < 0.25:
            continue

        bx0 = max(0, int(math.floor(min(x0s, x1s, x2s))))
        bx1 = min(size - 1, int(math.ceil(max(x0s, x1s, x2s))))
        by0 = max(0, int(math.floor(min(y0s, y1s, y2s))))
        by1 = min(size - 1, int(math.ceil(max(y0s, y1s, y2s))))
        if bx1 < bx0 or by1 < by0:
            continue

        xs = np.arange(bx0, bx1 + 1, dtype=np.float32) + 0.5
        ys = np.arange(by0, by1 + 1, dtype=np.float32) + 0.5
        gx, gy = np.meshgrid(xs, ys)
        w0 = ((y1s - y2s) * (gx - x2s) + (x2s - x1s) * (gy - y2s)) / denom
        w1 = ((y2s - y0s) * (gx - x2s) + (x0s - x2s) * (gy - y2s)) / denom
        w2 = 1.0 - w0 - w1
        inside = (w0 >= 0.0) & (w1 >= 0.0) & (w2 >= 0.0)
        if not np.any(inside):
            continue

        depth = w0 * z0 + w1 * z1 + w2 * z2
        sl = (slice(by0, by1 + 1), slice(bx0, bx1 + 1))
        vis = inside & (depth < zbuf[sl])
        if not np.any(vis):
            continue

        # Tangent / bitangent from triangle edges & UV deltas
        dp1, dp2 = p1 - p0, p2 - p0
        du1, du2 = uv[tri[1]] - uv[tri[0]], uv[tri[2]] - uv[tri[0]]
        det = du1[0] * du2[1] - du1[1] * du2[0]
        if abs(det) > 1e-8:
            t_vec = (dp1 * du2[1] - dp2 * du1[1]) / det
            b_vec = (dp2 * du1[0] - dp1 * du2[0]) / det
            t_len = np.linalg.norm(t_vec)
            b_len = np.linalg.norm(b_vec)
            t_vec = t_vec / t_len if t_len > 1e-6 else np.array([1.0, 0.0, 0.0], dtype=np.float32)
            b_vec = b_vec / b_len if b_len > 1e-6 else np.array([0.0, 1.0, 0.0], dtype=np.float32)
        else:
            t_vec = np.array([1.0, 0.0, 0.0], dtype=np.float32)
            b_vec = np.array([0.0, 1.0, 0.0], dtype=np.float32)

        u_v = np.clip(w0[vis] * uv[tri[0], 0] + w1[vis] * uv[tri[1], 0] + w2[vis] * uv[tri[2], 0], 0.0, 0.9999)
        v_v = np.clip(w0[vis] * uv[tri[0], 1] + w1[vis] * uv[tri[1], 1] + w2[vis] * uv[tri[2], 1], 0.0, 0.9999)

        # Sample textures
        au = np.clip((u_v * aw).astype(np.int32), 0, aw - 1)
        av = np.clip((v_v * ah).astype(np.int32), 0, ah - 1)
        mu = np.clip((u_v * mw).astype(np.int32), 0, mw - 1)
        mv = np.clip((v_v * mh).astype(np.int32), 0, mh - 1)

        c_alb = alb[av, au]
        tn = nrm_t[av, au] + det_t[av, au] * np.array([0.55, 0.55, 0.0], dtype=np.float32)
        tn[:, 2] = np.sqrt(np.clip(1.0 - np.clip(tn[:, 0] ** 2 + tn[:, 1] ** 2, 0.0, 0.90), 0.10, 1.0))
        rough = np.clip(mat[mv, mu, 1], 0.15, 0.98)
        ao = np.clip(mat[mv, mu, 2], 0.25, 1.0)

        # Interpolated smooth geometric normal + Gram-Schmidt orthogonalized tangent frame (zero faceting!)
        gn = w0[vis, None] * nrm[tri[0]] + w1[vis, None] * nrm[tri[1]] + w2[vis, None] * nrm[tri[2]]
        gn /= np.maximum(np.linalg.norm(gn, axis=-1, keepdims=True), 1e-6)
        t_orth = t_vec[None, :] - gn * np.sum(gn * t_vec[None, :], axis=-1, keepdims=True)
        t_orth /= np.maximum(np.linalg.norm(t_orth, axis=-1, keepdims=True), 1e-6)
        b_orth = np.cross(gn, t_orth)
        if np.dot(np.cross(nrm[tri[0]], t_vec), b_vec) < 0.0:
            b_orth = -b_orth
        wn = gn * tn[:, 2:3] + t_orth * tn[:, 0:1] + b_orth * tn[:, 1:2]
        wn /= np.maximum(np.linalg.norm(wn, axis=-1, keepdims=True), 1e-6)

        # Simple warm studio PBR lighting (key + warm SSS wrap + Blinn-Phong specular + rim)
        ndotl = np.clip(wn @ light_dir, 0.0, 1.0)
        wrap = np.clip((wn @ light_dir + 0.35) / 1.35, 0.0, 1.0)
        fill = np.clip(wn @ fill_dir, 0.0, 1.0)

        v_pos = w0[vis, None] * p0 + w1[vis, None] * p1 + w2[vis, None] * p2
        v_dir = cam_pos[None, :] - v_pos
        v_dir /= np.maximum(np.linalg.norm(v_dir, axis=-1, keepdims=True), 1e-6)
        half_v = light_dir[None, :] + v_dir
        half_v /= np.maximum(np.linalg.norm(half_v, axis=-1, keepdims=True), 1e-6)
        ndoth = np.clip(np.sum(wn * half_v, axis=-1), 0.0, 1.0)
        shininess = np.clip(2.0 / (rough ** 4 + 0.02) - 2.0, 4.0, 120.0)
        spec = np.power(ndoth, shininess) * (1.0 - rough) * 0.42

        key_col = np.array([1.05, 0.96, 0.88], dtype=np.float32)
        fill_col = np.array([0.42, 0.38, 0.45], dtype=np.float32)
        sss_tint = np.array([1.08, 0.90, 0.84], dtype=np.float32)

        lit = (
            c_alb * (0.20 * ao[:, None]
                     + 0.78 * (ndotl[:, None] * key_col + 0.22 * wrap[:, None] * sss_tint) * ao[:, None]
                     + 0.30 * fill[:, None] * fill_col * ao[:, None])
            + spec[:, None] * key_col * ao[:, None]
        )
        # Subtle filmic tone curve
        lit = lit / (lit + 0.42) * 1.36
        img[sl][vis] = np.clip(lit, 0.0, 1.0)
        zbuf[sl][vis] = depth[vis]

    return Image.fromarray(np.clip(np.round(img * 255.0), 0, 255).astype(np.uint8), mode="RGB")


# ---- Stock extraction + .dgtex encoding + validation ----------------------------------------------

def extract_stock_assets(game_dir: pathlib.Path, openrage: pathlib.Path, tmp_dir: pathlib.Path) -> tuple[pathlib.Path, dict[str, Image.Image], dict[str, dict]]:
    stock_dir = tmp_dir / "stock"
    stock_dir.mkdir(parents=True, exist_ok=True)

    # 1) Export Lucia's exact high-LOD foot mesh (.glb)
    glb_path = stock_dir / "feet_fr1_000_nude_cull_hi.glb"
    if not glb_path.is_file():
        r = subprocess.run(
            [str(openrage), "--game", str(game_dir), "model",
             "packs.rpf/packs/base/models/metapeds_f.rpf/feet_fr1_000_nude_cull+hi.#dd",
             "-o", str(glb_path)],
            capture_output=True, text=True, check=True,
        )
        if not glb_path.is_file():
            raise RuntimeError(f"openrage failed to export GLB: {r.stderr}")

    # 2) Read stock pool directories & export stock PNGs
    pools_cache: dict[str, dict] = {}
    stock_imgs: dict[str, Image.Image] = {}
    tex_meta: dict[str, dict] = {}
    for role, spec in LUCIA_TEXTURES.items():
        pool_path = game_dir / spec["pool"]
        if spec["pool"] not in pools_cache:
            pools_cache[spec["pool"]] = ttpf.read_pool_directory(pool_path)
        pool = pools_cache[spec["pool"]]
        key = spec["key"]
        if key not in pool["index_of"]:
            raise RuntimeError(f"Stock key 0x{key:016X} ({role}) missing in {pool_path}")
        idx = pool["index_of"][key]
        record = pool["records"][idx]
        info = ttpf.descriptor_fields(record)
        sub = stock_dir / role
        sub.mkdir(exist_ok=True)
        pngs = list(sub.glob("*.png"))
        if not pngs:
            subprocess.run(
                [str(openrage), "ttpf", str(pool_path), "--from", str(idx), "--count", "1", "-o", str(sub)],
                capture_output=True, text=True, check=True,
            )
            pngs = list(sub.glob("*.png"))
        if not pngs:
            raise RuntimeError(f"openrage failed to export {role} (0x{key:016X})")
        stock_imgs[role] = Image.open(pngs[0]).copy()
        tex_meta[role] = {
            "pool": pool,
            "pool_rel": spec["pool"],
            "key": key,
            "idx": idx,
            "record": record,
            "info": info,
            "normal_map": spec["normal_map"],
        }
    return glb_path, stock_imgs, tex_meta


def encode_dgtex_for_role(
    png_path: pathlib.Path,
    meta: dict,
    out_path: pathlib.Path,
) -> dict:
    info = meta["info"]
    tile = ttpf.tile_for_mode(info["mode"])
    w, h, used_mips, used_fmt, raw, layout = ttpf.encode_png(
        png_path,
        info["format"],
        info["mips"],
        tile,
        size=(info["width"], info["height"]),
        normal_map=meta["normal_map"],
    )
    pieces = ttpf.template_pieces(meta["pool"], meta["record"], len(raw)) or ttpf.level_pieces(layout)
    if len(pieces) > 32 or sum(pieces) != len(raw):
        raise RuntimeError(f"Invalid piece split for {out_path.name}")
    dgtex.write_dgtex(
        out_path,
        action=dgtex.REPLACE,
        key=meta["key"],
        record=meta["record"],
        align=tile,
        pool_rel=meta["pool_rel"],
        data=raw,
        pieces=pieces,
    )
    # Immediate strict verification via VISE's own read_dgtex!
    parsed = dgtex.read_dgtex(out_path)
    assert parsed["action"] == dgtex.REPLACE
    assert parsed["key"] == meta["key"]
    assert parsed["pool_rel"] == meta["pool_rel"]
    assert parsed["record"][:8] == meta["record"][:8], "Record shape/format mismatch!"
    assert sum(parsed["pieces"]) == len(parsed["data"])
    return {
        "file": out_path.name,
        "key": f"0x{meta['key']:016X}",
        "pool": meta["pool_rel"],
        "format": ttpf.format_name(used_fmt),
        "width": w,
        "height": h,
        "mips": used_mips,
        "bytes": out_path.stat().st_size,
        "pieces": len(pieces),
        "sha256": hashlib.sha256(out_path.read_bytes()).hexdigest()[:16],
    }


def verify_output_dir(out_dir: pathlib.Path, game_dir: pathlib.Path) -> int:
    pools_cache: dict[str, dict] = {}
    checked = 0
    for preset in PRESETS:
        pdir = out_dir / preset
        manifest = pdir / "preset.json"
        if not manifest.is_file():
            raise SystemExit(f"Missing manifest: {manifest}")
        meta = json.loads(manifest.read_text(encoding="utf-8"))
        assert meta["preset"] == preset
        for role, spec in LUCIA_TEXTURES.items():
            f = pdir / f"kiffeurs_lucia_feet_{role}.dgtex"
            if not f.is_file():
                raise SystemExit(f"Missing .dgtex: {f}")
            parsed = dgtex.read_dgtex(f)
            assert parsed["action"] == dgtex.REPLACE
            assert parsed["key"] == spec["key"]
            assert parsed["pool_rel"].lower() == spec["pool"].lower()
            if spec["pool"] not in pools_cache:
                pools_cache[spec["pool"]] = ttpf.read_pool_directory(game_dir / spec["pool"])
            pool = pools_cache[spec["pool"]]
            idx = pool["index_of"][spec["key"]]
            stock_rec = pool["records"][idx]
            assert parsed["record"][:8] == stock_rec[:8], f"{f}: header dims/fmt mismatch"
            checked += 1
    print(f"VERIFIED {checked} .dgtex files across {len(PRESETS)} presets: ALL OK")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--game", default=r"E:\vodkaGTA\gamu\game", help="GTA VI game directory (read-only)")
    ap.add_argument("--openrage", default=str(ROOT / "_ref/openrage/target/release/openrage.exe"))
    ap.add_argument("--out", default=str(ROOT / "mod/kiffeurs/textures"), help="Output directory for preset packs")
    ap.add_argument("--tmp", default=None, help="Temporary working directory (put on F:\\ to avoid C:\\)")
    ap.add_argument("--presets", nargs="+", default=list(PRESETS), choices=list(PRESETS))
    ap.add_argument("--render-photos", action="store_true", help="Render 3D preview cards to companion/ui/photos/")
    ap.add_argument("--sheet", default=None, help="Optional comparison contact sheet PNG path")
    ap.add_argument("--install-to", nargs="*", default=[], help="Optional runner mods/textures/kiffeurs_feet dirs to install default clean pack")
    ap.add_argument("--verify-only", action="store_true", help="Only verify existing .dgtex files")
    args = ap.parse_args(argv)

    game_dir = pathlib.Path(args.game)
    out_dir = pathlib.Path(args.out)
    if args.verify_only:
        return verify_output_dir(out_dir, game_dir)

    t0 = time.time()
    own_tmp = args.tmp is None
    tmp_dir = pathlib.Path(args.tmp) if args.tmp else pathlib.Path(tempfile.mkdtemp(prefix="kiffeurs_feet_"))
    tmp_dir.mkdir(parents=True, exist_ok=True)

    try:
        print(f"[1/4] Reading Lucia stock assets from {game_dir} (read-only)...")
        glb_path, stock_imgs, tex_meta = extract_stock_assets(game_dir, pathlib.Path(args.openrage), tmp_dir)
        pos, nrm, uv, tris = load_glb_mesh(glb_path)
        print(f"      Mesh: {len(pos)} verts, {len(tris)} tris; 4 stock textures loaded ({time.time()-t0:.1f}s)")

        print("[2/4] Rasterizing exact 3D->UV anatomical masks (512x1024 and 1024x1024)...")
        attrs_512 = rasterize_uv_attributes(pos, nrm, uv, tris, 512, 1024)
        fields_512 = compute_anatomical_fields(attrs_512, 512, 1024)
        attrs_1024 = rasterize_uv_attributes(pos, nrm, uv, tris, 1024, 1024)
        fields_1024 = compute_anatomical_fields(attrs_1024, 1024, 1024)
        print(f"      Anatomical fields ready ({time.time()-t0:.1f}s)")

        photos_dir = ROOT / "companion/ui/photos"
        sheet_tiles: list[tuple[str, Image.Image, Image.Image]] = []
        if args.render_photos or args.sheet:
            print("      Rendering stock 3D foot preview (CPU, 0 VRAM)...")
            stock_sole = render_cpu_foot_preview(pos, nrm, uv, tris, stock_imgs["albedo"], stock_imgs["normal"], stock_imgs["material"], stock_imgs["detail_normal"], "sole", 420)
            stock_dors = render_cpu_foot_preview(pos, nrm, uv, tris, stock_imgs["albedo"], stock_imgs["normal"], stock_imgs["material"], stock_imgs["detail_normal"], "dorsum", 420)
            sheet_tiles.append(("stock", stock_sole, stock_dors))
            if args.render_photos:
                stock_sole.save(photos_dir / "skin_stock.jpg", quality=92)

        print(f"[3/4] Synthesizing & encoding {len(args.presets)} .dgtex preset packs...")
        for preset in args.presets:
            tp = time.time()
            imgs = synthesize_preset(preset, stock_imgs, fields_512, fields_1024)
            pdir = out_dir / preset
            pdir.mkdir(parents=True, exist_ok=True)
            work_pngs = tmp_dir / f"png_{preset}"
            work_pngs.mkdir(exist_ok=True)
            records = []
            for role, im in imgs.items():
                png_path = work_pngs / f"{role}.png"
                im.save(png_path)
                dg_out = pdir / f"kiffeurs_lucia_feet_{role}.dgtex"
                rec = encode_dgtex_for_role(png_path, tex_meta[role], dg_out)
                records.append(rec)
            manifest = {
                "schema": "kiffeurs.feet_textures.v1",
                "preset": preset,
                "fr": PRESET_META[preset]["fr"],
                "en": PRESET_META[preset]["en"],
                "files": records,
            }
            (pdir / "preset.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"      preset '{preset}': {len(records)} .dgtex encoded & verified in {time.time()-tp:.1f}s")

            if args.render_photos or args.sheet:
                sole_im = render_cpu_foot_preview(pos, nrm, uv, tris, imgs["albedo"], imgs["normal"], imgs["material"], imgs["detail_normal"], "sole", 420)
                dors_im = render_cpu_foot_preview(pos, nrm, uv, tris, imgs["albedo"], imgs["normal"], imgs["material"], imgs["detail_normal"], "dorsum", 420)
                sheet_tiles.append((preset, sole_im, dors_im))
                if args.render_photos:
                    sole_im.save(photos_dir / f"skin_{preset}.jpg", quality=92)

        if args.sheet and sheet_tiles:
            cw, ch = 420, 420
            sheet = Image.new("RGB", (cw * len(sheet_tiles), ch * 2 + 40), (22, 24, 27))
            draw = ImageDraw.Draw(sheet)
            for idx, (lbl, sole_im, dors_im) in enumerate(sheet_tiles):
                sheet.paste(sole_im, (idx * cw, 32))
                sheet.paste(dors_im, (idx * cw, 32 + ch + 8))
                draw.text((idx * cw + 12, 8), lbl.upper(), fill=(232, 234, 239))
            sheet_p = pathlib.Path(args.sheet)
            sheet_p.parent.mkdir(parents=True, exist_ok=True)
            sheet.save(sheet_p, quality=94)
            print(f"      Comparison contact sheet saved: {sheet_p}")

        if args.install_to:
            src = out_dir / "clean"
            for dest_str in args.install_to:
                dest = pathlib.Path(dest_str)
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(src, dest)
                print(f"      Installed default 'clean' pack -> {dest}")

        print(f"[4/4] Running final verification...")
        verify_output_dir(out_dir, game_dir)
        print(f"Done in {time.time()-t0:.1f}s")
    finally:
        if own_tmp and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
