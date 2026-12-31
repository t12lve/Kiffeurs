"""Générateur des textures de reflets miroir / vernis gel haute brillance (.dgtex pour vise-textures.asi)
pour les ongles de mains (et pieds) vanilles de Lucia.

Lit les textures PBR material & normal d'origine en lecture seule depuis le dossier du jeu,
pousse la rugosité (canal G) à 0.025–0.045 (effet gel liquide / vernis miroir) tout en conservant
le comportement diélectrique (zéro chrome métallique), lisse légèrement les normales tangentes pour
des rubans de reflets RT/SSR continus, et écrit les packs .dgtex dans mod/kiffeurs/textures/ongles/.

Usage :
  python outils/ongles_reflets.py --game "E:\\vodkaGTA\\gamu\\game" --out mod/kiffeurs/textures/ongles --tmp F:\\kiffeur_tmp_v12
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
VISE_TEX = ROOT / "_ref/vise/scripts/stream-texture"
if str(VISE_TEX) not in sys.path:
    sys.path.insert(0, str(VISE_TEX))

import dgtex  # noqa: E402
import ttpf  # noqa: E402

# Verified GTA VI 1.0.2.1 texture keys from Lucia's vanilla fingernail drawables (metapeds_f.rpf)
FINGERNAIL_TEXTURES = [
    {"id": "fn_000_long_mat",   "role": "material", "key": 0x278B63564C65CB2E, "pool": r"data\ttdb\peds\ttdb_peds_2_3.ttpf", "normal_map": False},
    {"id": "fn_001_long_mat",   "role": "material", "key": 0x118BEA4E062720CE, "pool": r"data\ttdb\peds\ttdb_peds_2_3.ttpf", "normal_map": False},
    {"id": "fn_002_long_mat",   "role": "material", "key": 0xB05A51251B48ED8B, "pool": r"data\ttdb\peds\ttdb_peds_3_3.ttpf", "normal_map": False},
    {"id": "fn_000_short_mat",  "role": "material", "key": 0x48E50567778ADED5, "pool": r"data\ttdb\peds\ttdb_peds_1_3.ttpf", "normal_map": False},
    {"id": "fn_001_medium_mat", "role": "material", "key": 0xD9EED50BF388570D, "pool": r"data\ttdb\peds\ttdb_peds_1_3.ttpf", "normal_map": False},
    {"id": "fn_000_long_nrm",   "role": "normal",   "key": 0x4AF9DA9CC3B0D26D, "pool": r"data\ttdb\peds\ttdb_peds_1_3.ttpf", "normal_map": True},
    {"id": "fn_001_long_nrm",   "role": "normal",   "key": 0x6A3A5D94411D7721, "pool": r"data\ttdb\peds\ttdb_peds_1_3.ttpf", "normal_map": True},
    {"id": "fn_002_long_nrm",   "role": "normal",   "key": 0x94C5850048668828, "pool": r"data\ttdb\peds\ttdb_peds_0_3.ttpf", "normal_map": True},
    {"id": "fn_000_short_nrm",  "role": "normal",   "key": 0x9C307FD327990BC0, "pool": r"data\ttdb\peds\ttdb_peds_0_3.ttpf", "normal_map": True},
]


def process_material(im: Image.Image) -> Image.Image:
    """Push nail-plate Roughness (G channel) to 0.028..0.042 (liquid-glass gel) while keeping dielectric A untouched."""
    arr = np.asarray(im.convert("RGBA"), dtype=np.float32) / 255.0
    g = arr[:, :, 1]
    # Preserve relative micro-variation (cuticle vs apex) compressed into [0.026 .. 0.045]
    g_min, g_max = float(g.min()), float(g.max())
    g_norm = (g - g_min) / max(g_max - g_min, 1e-4)
    arr[:, :, 1] = np.clip(0.026 + 0.018 * g_norm, 0.025, 0.045)
    # Subtle cuticle AO reinforcement in R channel where stock R dips
    arr[:, :, 0] = np.clip(arr[:, :, 0] * 0.98 + 0.02, 0.0, 1.0)
    return Image.fromarray(np.clip(np.round(arr * 255.0), 0, 255).astype(np.uint8), mode="RGBA")


def process_normal(im: Image.Image) -> Image.Image:
    """Neutralize dark UV-gutter background (r<95 & g<95) to (127,127,255) before smoothing, then renormalize."""
    arr = np.asarray(im.convert("RGBA"), dtype=np.float32)
    bg = (arr[:, :, 0] < 95.0) & (arr[:, :, 1] < 95.0)
    arr[bg, 0] = 127.5
    arr[bg, 1] = 127.5
    arr[bg, 2] = 255.0
    clean = Image.fromarray(np.clip(np.round(arr), 0, 255).astype(np.uint8), mode="RGBA")
    r, g, b, a = clean.split()
    r = r.filter(ImageFilter.GaussianBlur(radius=1.6))
    g = g.filter(ImageFilter.GaussianBlur(radius=1.6))
    nx = np.asarray(r, dtype=np.float32) / 127.5 - 1.0
    ny = np.asarray(g, dtype=np.float32) / 127.5 - 1.0
    nz = np.sqrt(np.clip(1.0 - np.clip(nx * nx + ny * ny, 0.0, 0.92), 0.08, 1.0))
    n_len = np.sqrt(nx * nx + ny * ny + nz * nz)
    nx, ny, nz = nx / n_len, ny / n_len, nz / n_len
    out_rgb = np.stack([
        np.clip(np.round((nx * 0.5 + 0.5) * 255.0), 0, 255),
        np.clip(np.round((ny * 0.5 + 0.5) * 255.0), 0, 255),
        np.clip(np.round((nz * 0.5 + 0.5) * 255.0), 0, 255),
        np.asarray(a, dtype=np.float32),
    ], axis=-1).astype(np.uint8)
    return Image.fromarray(out_rgb, mode="RGBA")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--game", default=r"E:\vodkaGTA\gamu\game")
    ap.add_argument("--openrage", default=str(ROOT / "_ref/openrage/target/release/openrage.exe"))
    ap.add_argument("--out", default=str(ROOT / "mod/kiffeurs/textures/ongles"))
    ap.add_argument("--tmp", default=None)
    args = ap.parse_args(argv)

    game_dir = pathlib.Path(args.game)
    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    own_tmp = args.tmp is None
    tmp_dir = pathlib.Path(args.tmp) if args.tmp else pathlib.Path(tempfile.mkdtemp(prefix="kiffeurs_ongles_reflets_"))
    tmp_dir.mkdir(parents=True, exist_ok=True)

    try:
        pools: dict[str, dict] = {}
        manifest_files = []
        for spec in FINGERNAIL_TEXTURES:
            pool_rel = spec["pool"]
            pool_path = game_dir / pool_rel
            if pool_rel not in pools:
                pools[pool_rel] = ttpf.read_pool_directory(pool_path)
            pool = pools[pool_rel]
            key = spec["key"]
            if key not in pool["index_of"]:
                raise RuntimeError(f"Key 0x{key:016X} missing in {pool_path}")
            idx = pool["index_of"][key]
            record = pool["records"][idx]
            info = ttpf.descriptor_fields(record)

            sub = tmp_dir / spec["id"]
            sub.mkdir(parents=True, exist_ok=True)
            pngs = list(sub.glob("*.png"))
            if not pngs:
                subprocess.run(
                    [args.openrage, "ttpf", str(pool_path), "--from", str(idx), "--count", "1", "-o", str(sub)],
                    capture_output=True, text=True, check=True,
                )
                pngs = list(sub.glob("*.png"))
            src_im = Image.open(pngs[0]).copy()
            proc_im = process_material(src_im) if spec["role"] == "material" else process_normal(src_im)

            proc_png = sub / "proc.png"
            proc_im.save(proc_png)

            tile = ttpf.tile_for_mode(info["mode"])
            w, h, used_mips, used_fmt, raw, layout = ttpf.encode_png(
                proc_png,
                info["format"],
                info["mips"],
                tile,
                size=(info["width"], info["height"]),
                normal_map=spec["normal_map"],
            )
            pieces = ttpf.template_pieces(pool, record, len(raw)) or ttpf.level_pieces(layout)
            if len(pieces) > 32 or sum(pieces) != len(raw):
                raise RuntimeError(f"Invalid piece split for {spec['id']}")

            out_dgtex = out_dir / f"kiffeurs_{spec['id']}.dgtex"
            dgtex.write_dgtex(
                out_dgtex,
                action=dgtex.REPLACE,
                key=key,
                record=record,
                align=tile,
                pool_rel=pool_rel,
                data=raw,
                pieces=pieces,
            )
            parsed = dgtex.read_dgtex(out_dgtex)
            assert parsed["action"] == dgtex.REPLACE
            assert parsed["key"] == key
            assert parsed["record"][:8] == record[:8]
            assert sum(parsed["pieces"]) == len(parsed["data"])

            manifest_files.append({
                "file": out_dgtex.name,
                "role": spec["role"],
                "key": f"0x{key:016X}",
                "pool": pool_rel,
                "format": ttpf.format_name(used_fmt),
                "width": w,
                "height": h,
                "mips": used_mips,
                "bytes": out_dgtex.stat().st_size,
                "sha256": hashlib.sha256(out_dgtex.read_bytes()).hexdigest()[:16],
            })
            print(f"ok  {out_dgtex.name:30s} 0x{key:016X} ({ttpf.format_name(used_fmt)} {w}x{h}) {out_dgtex.stat().st_size} B")

        (out_dir / "reflets.json").write_text(json.dumps({"schema": "kiffeurs.nail_reflets.v1", "files": manifest_files}, indent=2) + "\n", encoding="utf-8")
        print(f"VERIFIED {len(manifest_files)}/{len(FINGERNAIL_TEXTURES)} nail-gloss .dgtex files -> {out_dir}")
    finally:
        if own_tmp and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
