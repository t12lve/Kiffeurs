# SPDX-License-Identifier: GPL-3.0-or-later
"""Automatic watermark & host-ready export tool for Kiffeurs screenshots.

Supports:
  - Single image:  python outils/watermark.py shot.png promo/screenshots/01_shot.jpg
  - Batch folder:  python outils/watermark.py Pictures/Kiffeurs promo/screenshots
  - Live watch:    python outils/watermark.py Pictures/Kiffeurs promo/screenshots --watch

Watermark styles (--style):
  - signature : Official Kiffeurs foot icon + KiFFEURS wordmark (marque/pied.png + marque/mot.png)
  - seal      : Nano Banana 'KIFFEURS · CONNOISSEUR EDITION' gold & crimson emblem (marque/badge_nano.png)
  - both      : Official signature bottom-left + subtle Connoisseur seal bottom-right

Automatically enforces mod-host upload limits (--max-width 1600, --max-bytes 1950000 < 2 MB).
"""

from __future__ import annotations

import argparse
import io
import time
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
PIED_LOGO = REPO_ROOT / "marque" / "pied.png"
MOT_LOGO = REPO_ROOT / "marque" / "mot.png"
SEAL_BADGE = REPO_ROOT / "marque" / "badge_nano.png"
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def extract_seal_rgba(badge_path: Path, size: int, backing_alpha: int = 135) -> Image.Image:
    """Load the Nano Banana black-background gold/crimson seal and turn it into clean RGBA."""
    raw = Image.open(badge_path).convert("RGBA")
    # Crop tight around non-black pixels so padding never shrinks the emblem.
    gray = raw.convert("L")
    mask_bbox = gray.point(lambda p: 255 if p > 18 else 0).getbbox()
    if mask_bbox:
        pad = max(4, round(min(raw.size) * 0.02))
        x0 = max(0, mask_bbox[0] - pad)
        y0 = max(0, mask_bbox[1] - pad)
        x1 = min(raw.width, mask_bbox[2] + pad)
        y1 = min(raw.height, mask_bbox[3] + pad)
        raw = raw.crop((x0, y0, x1, y1))

    raw = raw.resize((size, size), Image.Resampling.LANCZOS)
    r, g, b, _ = raw.split()
    max_rgb = ImageChops.lighter(ImageChops.lighter(r, g), b)
    # Smooth alpha ramp from pure black background (#000000) to crisp metallic strokes.
    alpha = max_rgb.point(lambda v: 0 if v < 14 else min(255, round((v - 14) * 1.45)))
    seal = Image.merge("RGBA", (r, g, b, alpha))

    if backing_alpha > 0:
        disc = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(disc)
        inset = max(2, round(size * 0.03))
        draw.ellipse((inset, inset, size - inset, size - inset), fill=(12, 10, 14, backing_alpha))
        disc = disc.filter(ImageFilter.GaussianBlur(radius=max(1.0, size * 0.015)))
        seal = Image.alpha_composite(disc, seal)
    return seal


def build_signature_overlay(
    canvas_size: tuple[int, int],
    *,
    position: str = "bottom-left",
    tagline: str = "",
    pied_path: Path = PIED_LOGO,
    mot_path: Path = MOT_LOGO,
) -> Image.Image:
    """Render the official KiFFEURS foot + wordmark watermark with soft drop shadow."""
    w, h = canvas_size
    short = min(w, h)
    icon_h = max(36, round(short * 0.072))

    pied = Image.open(pied_path).convert("RGBA")
    pied_w = max(1, round(pied.width * (icon_h / float(pied.height))))
    pied = pied.resize((pied_w, icon_h), Image.Resampling.LANCZOS)

    mot = Image.open(mot_path).convert("RGBA")
    mot_h = max(16, round(icon_h * 0.44))
    mot_w = max(1, round(mot.width * (mot_h / float(mot.height))))
    mot = mot.resize((mot_w, mot_h), Image.Resampling.LANCZOS)

    gap = max(6, round(icon_h * 0.18))
    margin_x = max(14, round(short * 0.022))
    margin_y = max(12, round(short * 0.020))

    total_w = pied_w + gap + mot_w
    if position == "bottom-right":
        x0 = w - margin_x - total_w
        y0 = h - margin_y - icon_h
    elif position == "top-left":
        x0 = margin_x
        y0 = margin_y
    elif position == "top-right":
        x0 = w - margin_x - total_w
        y0 = margin_y
    else:
        x0 = margin_x
        y0 = h - margin_y - icon_h

    fg = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    fg.alpha_composite(pied, (x0, y0))
    mot_y = y0 + (icon_h - mot_h) // 2 - (round(icon_h * 0.08) if tagline else 0)
    fg.alpha_composite(mot, (x0 + pied_w + gap, mot_y))

    if tagline:
        draw = ImageDraw.Draw(fg)
        font_px = max(10, round(icon_h * 0.19))
        font = None
        for candidate in (
            "C:/Windows/Fonts/bahnschrift.ttf",
            "C:/Windows/Fonts/seguisb.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
        ):
            if Path(candidate).exists():
                font = ImageFont.truetype(candidate, font_px)
                break
        if font is None:
            font = ImageFont.load_default()
        tx = float(x0 + pied_w + gap + 1)
        ty = mot_y + mot_h + max(2, round(icon_h * 0.05))
        tracking = max(1.2, font_px * 0.16)
        for ch in tagline.upper():
            draw.text((round(tx), ty), ch, font=font, fill=(244, 226, 206, 232))
            tx += font.getlength(ch) + tracking

    # Build soft ambient shadow from alpha channel for legibility on bright sand/concrete.
    _, _, _, a = fg.split()
    shadow_a = a.point(lambda v: round(v * 0.68))
    black = Image.new("L", (w, h), 0)
    shadow = Image.merge("RGBA", (black, black, black, shadow_a))
    offset = max(1, round(icon_h * 0.035))
    shifted = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shifted.alpha_composite(shadow, (offset, offset))
    shifted = shifted.filter(ImageFilter.GaussianBlur(radius=max(1.6, icon_h * 0.055)))

    return Image.alpha_composite(shifted, fg)


def watermark_image(
    src_path: str | Path,
    dst_path: str | Path,
    *,
    style: str = "signature",
    position: str = "bottom-left",
    tagline: str = "",
    max_width: int = 1600,
    quality: int = 92,
    max_bytes: int = 1_950_000,
) -> Path:
    src = Path(src_path)
    dst = Path(dst_path)
    dst.parent.mkdir(parents=True, exist_ok=True)

    im = Image.open(src).convert("RGBA")
    if max_width > 0 and im.width > max_width:
        scale = max_width / float(im.width)
        im = im.resize((max_width, max(1, round(im.height * scale))), Image.Resampling.LANCZOS)

    w, h = im.size
    short = min(w, h)

    if style in ("signature", "both"):
        sig_pos = "bottom-left" if style == "both" else position
        sig_layer = build_signature_overlay((w, h), position=sig_pos, tagline=tagline)
        im = Image.alpha_composite(im, sig_layer)

    if style in ("seal", "both") and SEAL_BADGE.exists():
        seal_size = max(54, round(short * (0.095 if style == "both" else 0.115)))
        seal = extract_seal_rgba(SEAL_BADGE, seal_size)
        margin_x = max(14, round(short * 0.022))
        margin_y = max(12, round(short * 0.020))
        seal_pos = "bottom-right" if style == "both" else position
        if seal_pos == "bottom-left":
            sx, sy = margin_x, h - margin_y - seal_size
        elif seal_pos == "top-left":
            sx, sy = margin_x, margin_y
        elif seal_pos == "top-right":
            sx, sy = w - margin_x - seal_size, margin_y
        else:
            sx, sy = w - margin_x - seal_size, h - margin_y - seal_size
        seal_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        seal_layer.alpha_composite(seal, (sx, sy))
        im = Image.alpha_composite(im, seal_layer)

    if dst.suffix.lower() in (".jpg", ".jpeg"):
        rgb = im.convert("RGB")
        q = quality
        while q >= 72:
            buf = io.BytesIO()
            rgb.save(buf, format="JPEG", quality=q, subsampling=0, optimize=True)
            data = buf.getvalue()
            if max_bytes <= 0 or len(data) <= max_bytes or q == 72:
                dst.write_bytes(data)
                break
            q -= 4
    else:
        im.save(dst, optimize=True)

    return dst


def process_batch(
    in_dir: Path,
    out_dir: Path,
    *,
    style: str,
    position: str,
    tagline: str,
    max_width: int,
    quality: int,
    max_bytes: int,
    seen: set[tuple[Path, int, int]] | None = None,
) -> int:
    count = 0
    for item in sorted(in_dir.iterdir()):
        if not item.is_file() or item.suffix.lower() not in IMAGE_EXTS:
            continue
        stat = item.stat()
        sig = (item.resolve(), stat.st_mtime_ns, stat.st_size)
        if seen is not None and sig in seen:
            continue
        out_file = out_dir / f"{item.stem}.jpg"
        watermark_image(
            item,
            out_file,
            style=style,
            position=position,
            tagline=tagline,
            max_width=max_width,
            quality=quality,
            max_bytes=max_bytes,
        )
        print(f"[ok] {item.name} -> {out_file} ({out_file.stat().st_size:,} B)")
        if seen is not None:
            seen.add(sig)
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply the Kiffeurs watermark to one screenshot or a folder.")
    parser.add_argument("input", help="Source image file OR folder of screenshots")
    parser.add_argument("output", help="Destination image file OR output folder")
    parser.add_argument("--style", choices=["signature", "seal", "both"], default="signature", help="Watermark style")
    parser.add_argument(
        "--position",
        choices=["bottom-left", "bottom-right", "top-left", "top-right"],
        default="bottom-left",
        help="Corner placement (ignored when --style both)",
    )
    parser.add_argument("--tagline", default="", help="Optional micro-tagline (e.g. 'FOR THOSE WHO KNOW' or 'ON SE SAIT')")
    parser.add_argument("--max-width", type=int, default=1600, help="Max width in px (0 = keep original)")
    parser.add_argument("--quality", type=int, default=92, help="Initial JPEG quality (default: 92)")
    parser.add_argument("--max-bytes", type=int, default=1_950_000, help="Cap JPEG under 2 MB for mod hosts (0 = uncapped)")
    parser.add_argument("--watch", action="store_true", help="Watch input folder and auto-watermark new screenshots")
    parser.add_argument("--interval", type=float, default=2.0, help="Watch poll interval in seconds")
    args = parser.parse_args()

    src = Path(args.input)
    dst = Path(args.output)

    if src.is_dir():
        seen: set[tuple[Path, int, int]] = set()
        n = process_batch(
            src,
            dst,
            style=args.style,
            position=args.position,
            tagline=args.tagline,
            max_width=args.max_width,
            quality=args.quality,
            max_bytes=args.max_bytes,
            seen=seen,
        )
        print(f"Batch complete: {n} screenshot(s) watermarked in {dst}")
        if args.watch:
            print(f"Watching {src} for new captures (Ctrl+C to stop)...")
            try:
                while True:
                    time.sleep(args.interval)
                    process_batch(
                        src,
                        dst,
                        style=args.style,
                        position=args.position,
                        tagline=args.tagline,
                        max_width=args.max_width,
                        quality=args.quality,
                        max_bytes=args.max_bytes,
                        seen=seen,
                    )
            except KeyboardInterrupt:
                print("Stopped watching.")
    else:
        out = watermark_image(
            src,
            dst,
            style=args.style,
            position=args.position,
            tagline=args.tagline,
            max_width=args.max_width,
            quality=args.quality,
            max_bytes=args.max_bytes,
        )
        print(f"[ok] Watermarked -> {out} ({out.stat().st_size:,} B)")


if __name__ == "__main__":
    main()
