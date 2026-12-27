# SPDX-License-Identifier: GPL-3.0-or-later
"""Generate pro 16:9 (1920x1080) and 1:1 (1200x1200) thumbnails for KiFFEURS
from REAL in-game captures and REAL Blender 3D renders.

Outputs (saved in promo/miniatures/, all capped < 1.8 MB for mod hosts & YouTube):
  - thumb_01_hero_16x9.jpg       / thumb_01_hero_1x1.jpg       (Hero close-up: bij_5 + 3D Blender jewels)
  - thumb_02_showcase_16x9.jpg   / thumb_02_showcase_1x1.jpg   (Multi-frame showcase: 4K bare feet + 4 Blender macros)
  - thumb_03_boudoir_16x9.jpg    / thumb_03_boudoir_1x1.jpg    (Dark Boudoir Noir & Gold + magnifier loupe)
"""

from __future__ import annotations

import io
import math
from pathlib import Path
from PIL import (
    Image,
    ImageChops,
    ImageDraw,
    ImageEnhance,
    ImageFilter,
    ImageFont,
    ImageOps,
)

ROOT = Path(r"d:\Kiffeur")
OUT = ROOT / "promo" / "miniatures"
CAP = ROOT / "essai" / "captures"
UI_PHOTOS = ROOT / "companion" / "ui" / "photos"
JEWELS_3D = ROOT / "launch-film" / "assets" / "jewels_preview"
SHOT_4K = Path(r"C:\Users\t12lve\Pictures\ShutterSix\2026-12-27_035346\shot_0001.png")
MOT_PNG = ROOT / "marque" / "mot.png"
PIED_PNG = ROOT / "marque" / "pied.png"
ARCHIVO = ROOT / "marque" / "fonts" / "Archivo.woff2"
BEBAS = Path(r"D:\ShutterSix\assets\fonts\BebasNeue-Regular.ttf")
SEGOE_BLK = Path(r"C:\Windows\Fonts\seguibl.ttf")
BAHNSCHRIFT = Path(r"C:\Windows\Fonts\bahnschrift.ttf")

GOLD = (236, 190, 92)
GOLD_BRIGHT = (252, 224, 148)
CRIMSON = (206, 24, 42)
CRIMSON_DARK = (138, 12, 26)
OBSIDIAN = (12, 9, 14)
CREAM = (248, 242, 234)


def load_font(size: int, style: str = "archivo_black") -> ImageFont.FreeTypeFont:
    if style == "bebas" and BEBAS.exists():
        return ImageFont.truetype(str(BEBAS), size)
    if style == "archivo_black" and ARCHIVO.exists():
        f = ImageFont.truetype(str(ARCHIVO), size)
        try:
            f.set_variation_by_axes([900, 100])
        except Exception:
            pass
        return f
    if style == "archivo_bold" and ARCHIVO.exists():
        f = ImageFont.truetype(str(ARCHIVO), size)
        try:
            f.set_variation_by_axes([700, 100])
        except Exception:
            pass
        return f
    if style == "archivo_med" and ARCHIVO.exists():
        f = ImageFont.truetype(str(ARCHIVO), size)
        try:
            f.set_variation_by_axes([500, 100])
        except Exception:
            pass
        return f
    return ImageFont.truetype(str(SEGOE_BLK if SEGOE_BLK.exists() else BAHNSCHRIFT), size)


def save_jpg_capped(im: Image.Image, path: Path, max_bytes: int = 1_800_000, quality: int = 94) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    rgb = im.convert("RGB")
    q = quality
    while q >= 76:
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=q, subsampling=0, optimize=True)
        data = buf.getvalue()
        if len(data) <= max_bytes or q == 76:
            path.write_bytes(data)
            print(f"[ok] {path.name:30s} {rgb.size[0]}x{rgb.size[1]}  {len(data)/1024:6.1f} KB (q={q})")
            return path
        q -= 3
    return path


def cinema_grade(
    im: Image.Image,
    *,
    contrast: float = 1.14,
    color: float = 1.18,
    brightness: float = 1.03,
    sharpness: float = 1.25,
    warmth: float = 0.04,
) -> Image.Image:
    rgb = im.convert("RGB")
    rgb = ImageEnhance.Brightness(rgb).enhance(brightness)
    rgb = ImageEnhance.Contrast(rgb).enhance(contrast)
    rgb = ImageEnhance.Color(rgb).enhance(color)
    if warmth > 0:
        r, g, b = rgb.split()
        r = r.point(lambda v: min(255, round(v * (1.0 + warmth))))
        b = b.point(lambda v: max(0, round(v * (1.0 - warmth * 0.7))))
        rgb = Image.merge("RGB", (r, g, b))
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.5, percent=int((sharpness - 1.0) * 180 + 40), threshold=2))
    return rgb.convert("RGBA")


def crop_cover(im: Image.Image, target_w: int, target_h: int, anchor_x: float = 0.5, anchor_y: float = 0.5) -> Image.Image:
    """Scale and crop to fill target_w x target_h with explicit focal anchor (0..1)."""
    w, h = im.size
    target_ratio = target_w / target_h
    cur_ratio = w / h
    if cur_ratio > target_ratio:
        new_w = round(h * target_ratio)
        left = round((w - new_w) * anchor_x)
        box = (left, 0, left + new_w, h)
    else:
        new_h = round(w / target_ratio)
        top = round((h - new_h) * anchor_y)
        box = (0, top, w, top + new_h)
    return im.crop(box).resize((target_w, target_h), Image.Resampling.LANCZOS)


def gradient_overlay(
    size: tuple[int, int],
    *,
    direction: str = "right",
    color: tuple[int, int, int] = OBSIDIAN,
    max_alpha: int = 235,
    start: float = 0.35,
    end: float = 0.92,
) -> Image.Image:
    w, h = size
    # Build fast 1D alpha ramp and stretch.
    if direction in ("left", "right"):
        strip = Image.new("L", (w, 1), 0)
        px = strip.load()
        for x in range(w):
            t = x / max(1, w - 1)
            if direction == "left":
                t = 1.0 - t
            if t <= start:
                a = 0
            elif t >= end:
                a = max_alpha
            else:
                u = (t - start) / (end - start)
                # Smoothstep
                u = u * u * (3 - 2 * u)
                a = round(u * max_alpha)
            px[x, 0] = a
        alpha = strip.resize((w, h), Image.Resampling.NEAREST)
    else:
        strip = Image.new("L", (1, h), 0)
        px = strip.load()
        for y in range(h):
            t = y / max(1, h - 1)
            if direction == "top":
                t = 1.0 - t
            if t <= start:
                a = 0
            elif t >= end:
                a = max_alpha
            else:
                u = (t - start) / (end - start)
                u = u * u * (3 - 2 * u)
                a = round(u * max_alpha)
            px[0, y] = a
        alpha = strip.resize((w, h), Image.Resampling.NEAREST)

    layer = Image.new("RGBA", (w, h), (*color, 255))
    layer.putalpha(alpha)
    return layer


def radial_glow(size: tuple[int, int], center: tuple[int, int], radius: int, color: tuple[int, int, int], max_alpha: int = 95) -> Image.Image:
    w, h = size
    # Draw small radial circle and blur for silky smooth glow.
    small_w, small_h = max(1, w // 4), max(1, h // 4)
    g = Image.new("RGBA", (small_w, small_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    cx, cy, r = center[0] // 4, center[1] // 4, max(8, radius // 4)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*color, max_alpha))
    g = g.filter(ImageFilter.GaussianBlur(radius=max(6, r // 2)))
    return g.resize((w, h), Image.Resampling.BILINEAR)


def vignette_overlay(size: tuple[int, int], strength: int = 120) -> Image.Image:
    w, h = size
    sw, sh = w // 6, h // 6
    mask = Image.new("L", (sw, sh), strength)
    d = ImageDraw.Draw(mask)
    mx, my = int(sw * 0.08), int(sh * 0.08)
    d.ellipse((mx, my, sw - mx, sh - my), fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=max(8, min(sw, sh) // 4)))
    alpha = mask.resize((w, h), Image.Resampling.BILINEAR)
    vig = Image.new("RGBA", (w, h), (*OBSIDIAN, 255))
    vig.putalpha(alpha)
    return vig


def draw_tracked_text(
    canvas: Image.Image,
    pos: tuple[int, int],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    *,
    tracking: float = 0.0,
    align: str = "left",
    shadow: bool = True,
    shadow_offset: int = 4,
    shadow_blur: float = 7.0,
    shadow_alpha: int = 200,
) -> tuple[int, int, int, int]:
    """Draw tracked text with smooth drop shadow. Returns (x0, y0, x1, y1)."""
    w, h = canvas.size
    # Compute total width
    widths = [font.getlength(ch) for ch in text]
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    bbox = font.getbbox(text)
    text_h = bbox[3] - bbox[1]

    x, y = pos
    if align == "center":
        x = round(x - total_w / 2)
    elif align == "right":
        x = round(x - total_w)

    fg = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    td = ImageDraw.Draw(fg)
    cx = float(x)
    for ch, adv in zip(text, widths):
        td.text((round(cx), y - bbox[1]), ch, font=font, fill=fill)
        cx += adv + tracking

    if shadow:
        _, _, _, a = fg.split()
        sa = a.point(lambda v: round(v * (shadow_alpha / 255.0)))
        blk = Image.new("L", (w, h), 0)
        sh = Image.merge("RGBA", (blk, blk, blk, sa))
        shifted = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        shifted.alpha_composite(sh, (shadow_offset, shadow_offset))
        shifted = shifted.filter(ImageFilter.GaussianBlur(radius=shadow_blur))
        canvas.alpha_composite(shifted)

    canvas.alpha_composite(fg)
    return (x, y, round(x + total_w), y + text_h)


def paste_wordmark(
    canvas: Image.Image,
    pos: tuple[int, int],
    height: int,
    *,
    align: str = "left",
    with_foot: bool = False,
) -> tuple[int, int, int, int]:
    """Place official KiFFEURS wordmark (and optional foot emblem) with clean drop shadow."""
    w, h = canvas.size
    mot = Image.open(MOT_PNG).convert("RGBA")
    mw = round(mot.width * (height / mot.height))
    mot = mot.resize((mw, height), Image.Resampling.LANCZOS)

    if with_foot:
        pied = Image.open(PIED_PNG).convert("RGBA")
        ph = round(height * 1.48)
        pw = round(pied.width * (ph / pied.height))
        pied = pied.resize((pw, ph), Image.Resampling.LANCZOS)
        gap = round(height * 0.24)
        total_w = pw + gap + mw
        total_h = ph
    else:
        pied = None
        gap = 0
        total_w = mw
        total_h = height

    x, y = pos
    if align == "center":
        x = round(x - total_w / 2)
    elif align == "right":
        x = round(x - total_w)

    fg = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if pied is not None:
        fg.alpha_composite(pied, (x, y))
        fg.alpha_composite(mot, (x + pied.width + gap, y + (total_h - height) // 2))
    else:
        fg.alpha_composite(mot, (x, y))

    _, _, _, a = fg.split()
    blk = Image.new("L", (w, h), 0)
    sh = Image.merge("RGBA", (blk, blk, blk, a.point(lambda v: round(v * 0.78))))
    shifted = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    off = max(3, height // 20)
    shifted.alpha_composite(sh, (off, off + 1))
    shifted = shifted.filter(ImageFilter.GaussianBlur(radius=max(4.0, height * 0.09)))
    canvas.alpha_composite(shifted)
    canvas.alpha_composite(fg)
    return (x, y, x + total_w, y + total_h)


def draw_pill(
    canvas: Image.Image,
    pos: tuple[int, int],
    text: str,
    font: ImageFont.FreeTypeFont,
    *,
    bg: tuple[int, int, int, int] = (*CRIMSON, 238),
    border: tuple[int, int, int, int] | None = (*GOLD_BRIGHT, 210),
    text_color: tuple[int, int, int, int] = (255, 255, 255, 255),
    pad_x: int = 24,
    pad_y: int = 12,
    tracking: float = 2.0,
    align: str = "left",
) -> tuple[int, int, int, int]:
    widths = [font.getlength(ch) for ch in text]
    tw = sum(widths) + tracking * max(0, len(text) - 1)
    bbox = font.getbbox(text)
    th = bbox[3] - bbox[1]
    pw = round(tw + pad_x * 2)
    ph = round(th + pad_y * 2)

    x, y = pos
    if align == "center":
        x = round(x - pw / 2)
    elif align == "right":
        x = round(x - pw)

    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # Shadow behind pill
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((x + 3, y + 6, x + pw + 3, y + ph + 6), radius=ph // 2, fill=(0, 0, 0, 165))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=8))
    canvas.alpha_composite(sh)

    d.rounded_rectangle(
        (x, y, x + pw, y + ph),
        radius=ph // 2,
        fill=bg,
        outline=border,
        width=2 if border else 0,
    )
    canvas.alpha_composite(layer)
    draw_tracked_text(
        canvas,
        (x + pad_x, y + pad_y),
        text,
        font,
        text_color,
        tracking=tracking,
        shadow=False,
    )
    return (x, y, x + pw, y + ph)


def load_blender_jewel(rel_path: str, target_size: int, rotate_deg: float = 0.0) -> Image.Image:
    im = Image.open(JEWELS_3D / rel_path).convert("RGBA")
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    if rotate_deg:
        im = im.rotate(rotate_deg, resample=Image.Resampling.BICUBIC, expand=True)
    im.thumbnail((target_size, target_size), Image.Resampling.LANCZOS)
    # Boost specular metallic pop
    rgb = ImageEnhance.Contrast(im.convert("RGB")).enhance(1.18)
    rgb = ImageEnhance.Color(rgb).enhance(1.20)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.2, percent=95, threshold=2))
    out = rgb.convert("RGBA")
    out.putalpha(im.split()[3])
    return out


def paste_floating_jewel(
    canvas: Image.Image,
    jewel: Image.Image,
    center: tuple[int, int],
    *,
    glow_color: tuple[int, int, int] = GOLD,
    glow_alpha: int = 75,
    shadow_offset: tuple[int, int] = (10, 18),
) -> None:
    cx, cy = center
    x = cx - jewel.width // 2
    y = cy - jewel.height // 2
    if glow_alpha > 0:
        canvas.alpha_composite(radial_glow(canvas.size, center, int(max(jewel.size) * 0.72), glow_color, glow_alpha))

    # Realistic 3D drop shadow
    _, _, _, a = jewel.split()
    blk = Image.new("L", jewel.size, 0)
    sh = Image.merge("RGBA", (blk, blk, blk, a.point(lambda v: round(v * 0.72))))
    sh_layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sh_layer.alpha_composite(sh, (x + shadow_offset[0], y + shadow_offset[1]))
    sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(radius=14))
    canvas.alpha_composite(sh_layer)
    canvas.alpha_composite(jewel, (x, y))


def crop_grid_tile(path: Path, cols: int, rows: int, col: int, row: int, strip_top: int = 34) -> Image.Image:
    im = Image.open(path).convert("RGB")
    tw = im.width // cols
    th = im.height // rows
    x0 = col * tw + 4
    y0 = row * th + strip_top
    x1 = (col + 1) * tw - 4
    y1 = (row + 1) * th - 4
    return im.crop((x0, y0, x1, y1))


def paste_framed_card(
    canvas: Image.Image,
    photo: Image.Image,
    box: tuple[int, int, int, int],
    *,
    radius: int = 20,
    border_color: tuple[int, int, int, int] = (*GOLD, 235),
    border_w: int = 4,
    label: str = "",
    label_font: ImageFont.FreeTypeFont | None = None,
) -> None:
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    card = crop_cover(photo, bw, bh, 0.5, 0.5).convert("RGBA")

    # Rounded mask
    mask = Image.new("L", (bw, bh), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=radius, fill=255)
    card.putalpha(mask)

    # Soft drop shadow
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((x0 + 6, y0 + 10, x1 + 6, y1 + 10), radius=radius, fill=(0, 0, 0, 175))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=12))
    canvas.alpha_composite(sh)

    # Optional bottom caption gradient inside card
    if label and label_font:
        cap_grad = gradient_overlay((bw, bh), direction="bottom", color=(8, 6, 10), max_alpha=215, start=0.58, end=0.98)
        card = Image.alpha_composite(card, cap_grad)
        card.putalpha(mask)

    canvas.alpha_composite(card, (x0, y0))

    # Crisp gold frame
    border_layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(border_layer)
    bd.rounded_rectangle((x0, y0, x1, y1), radius=radius, outline=border_color, width=border_w)
    canvas.alpha_composite(border_layer)

    if label and label_font:
        draw_tracked_text(
            canvas,
            (x0 + 18, y1 - 38),
            label,
            label_font,
            (255, 248, 238, 248),
            tracking=1.6,
            shadow=True,
            shadow_offset=2,
            shadow_blur=3.0,
        )


def paste_loupe_circle(
    canvas: Image.Image,
    photo: Image.Image,
    center: tuple[int, int],
    diameter: int,
    *,
    border_color: tuple[int, int, int, int] = (*GOLD_BRIGHT, 255),
    border_w: int = 6,
    pointer_to: tuple[int, int] | None = None,
    caption: str = "",
) -> None:
    cx, cy = center
    r = diameter // 2
    x0, y0, x1, y1 = cx - r, cy - r, cx + r, cy + r

    # Subtle callout line first (behind circle)
    if pointer_to is not None:
        line_layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(line_layer)
        # Edge point on circle toward target
        dx, dy = pointer_to[0] - cx, pointer_to[1] - cy
        dist = max(1.0, math.hypot(dx, dy))
        sx = round(cx + (dx / dist) * (r + 4))
        sy = round(cy + (dy / dist) * (r + 4))
        ld.line((sx, sy, pointer_to[0], pointer_to[1]), fill=(*GOLD_BRIGHT, 220), width=3)
        ld.ellipse((pointer_to[0] - 8, pointer_to[1] - 8, pointer_to[0] + 8, pointer_to[1] + 8), fill=(*CRIMSON, 245), outline=(*GOLD_BRIGHT, 255), width=2)
        canvas.alpha_composite(line_layer)

    # Outer glow + shadow
    canvas.alpha_composite(radial_glow(canvas.size, center, int(r * 1.35), GOLD, 65))
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse((x0 + 8, y0 + 14, x1 + 8, y1 + 14), fill=(0, 0, 0, 195))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=14))
    canvas.alpha_composite(sh)

    disc = crop_cover(photo, diameter, diameter, 0.5, 0.5).convert("RGBA")
    mask = Image.new("L", (diameter, diameter), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, diameter - 1, diameter - 1), fill=255)
    disc.putalpha(mask)
    canvas.alpha_composite(disc, (x0, y0))

    ring = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rd.ellipse((x0, y0, x1, y1), outline=border_color, width=border_w)
    rd.ellipse((x0 + border_w + 2, y0 + border_w + 2, x1 - border_w - 2, y1 - border_w - 2), outline=(12, 10, 14, 160), width=2)
    canvas.alpha_composite(ring)

    if caption:
        f = load_font(max(18, diameter // 13), "archivo_black")
        draw_pill(
            canvas,
            (cx, y1 - max(22, diameter // 12)),
            caption,
            f,
            bg=(14, 11, 17, 238),
            border=(*GOLD, 225),
            text_color=(*GOLD_BRIGHT, 255),
            pad_x=18,
            pad_y=7,
            tracking=1.8,
            align="center",
        )


# ==============================================================================
# PACK 1 — THE HERO CLOSE-UP (bij_5 in-game + floating 3D Blender jewels)
# ==============================================================================

def make_pack1_16x9() -> Path:
    W, H = 1920, 1080
    # Crop bij_5 cleanly (drop tiny bottom-right VISE watermark at ~1860,1050) and push foot nicely left-center
    raw = Image.open(CAP / "bij_5.jpg").convert("RGB")
    raw = raw.crop((0, 0, 1840, 1035))
    base = crop_cover(raw, W, H, anchor_x=0.18, anchor_y=0.52)
    canvas = cinema_grade(base, contrast=1.18, color=1.22, brightness=1.06, sharpness=1.35, warmth=0.05)

    # Dark cinematic backdrop sweep on the right for ultra-crisp text & floating 3D jewels
    canvas.alpha_composite(gradient_overlay((W, H), direction="right", color=(10, 7, 13), max_alpha=245, start=0.38, end=0.80))
    canvas.alpha_composite(vignette_overlay((W, H), strength=105))
    # Subtle warm crimson-gold rim glow behind jewels
    canvas.alpha_composite(radial_glow((W, H), (1450, 790), 340, CRIMSON, 60))
    canvas.alpha_composite(radial_glow((W, H), (1650, 720), 280, GOLD, 55))

    # Top-left discreet authentic badge
    f_badge = load_font(23, "archivo_bold")
    draw_pill(
        canvas,
        (68, 58),
        "REAL IN-GAME CAPTURE · GTA VI",
        f_badge,
        bg=(14, 11, 18, 205),
        border=(*GOLD, 190),
        text_color=(245, 236, 220, 245),
        pad_x=22,
        pad_y=11,
        tracking=2.0,
    )

    # Right editorial hero stack
    rx = 1835
    paste_wordmark(canvas, (rx, 76), height=114, align="right")

    # Gold hairline divider
    line = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(line).rectangle((1240, 218, rx, 222), fill=(*GOLD, 215))
    canvas.alpha_composite(line)

    # Big killer headline (2 lines, readable even at 240px!)
    f_num = load_font(124, "bebas")
    f_sub = load_font(62, "archivo_black")
    draw_tracked_text(canvas, (rx, 244), "29 CUSTOM JEWELS", f_num, (*GOLD_BRIGHT, 255), tracking=3.5, align="right")
    draw_tracked_text(canvas, (rx, 380), "20 POLISHES · 13 LOOKS", f_sub, (255, 255, 255, 252), tracking=1.4, align="right")

    f_pill = load_font(26, "archivo_black")
    draw_pill(
        canvas,
        (rx, 468),
        "FOR THOSE WHO KNOW  ·  LUCIA PC MOD",
        f_pill,
        bg=(*CRIMSON, 242),
        border=(*GOLD_BRIGHT, 220),
        pad_x=28,
        pad_y=13,
        tracking=1.8,
        align="right",
    )

    # Real 3D Blender Cycles jewels floating cleanly in the lower-right showcase zone
    couronne = load_blender_jewel("couronne/f0032.png", 330, rotate_deg=-10)
    serpent = load_blender_jewel("serpent/f0026.png", 295, rotate_deg=14)
    payal = load_blender_jewel("payal/f0037.png", 285, rotate_deg=-12)
    paste_floating_jewel(canvas, payal, (1715, 735), glow_color=(210, 220, 240), glow_alpha=45)
    paste_floating_jewel(canvas, serpent, (1475, 845), glow_color=GOLD, glow_alpha=70)
    paste_floating_jewel(canvas, couronne, (1245, 745), glow_color=GOLD_BRIGHT, glow_alpha=85)

    # Subtle micro-caption under the 3D Blender jewels
    f_micro = load_font(22, "archivo_bold")
    draw_tracked_text(
        canvas,
        (rx, 995),
        "ORIGINAL 3D MODELS SCULPTED IN BLENDER",
        f_micro,
        (232, 214, 186, 228),
        tracking=3.0,
        align="right",
    )

    return save_jpg_capped(canvas, OUT / "thumb_01_hero_16x9.jpg")


def make_pack1_1x1() -> Path:
    S = 1200
    raw = Image.open(CAP / "bij_5.jpg").convert("RGB")
    # Include more upper foot so the toes sit lower and breathing room opens for floating 3D jewels
    foot_crop = raw.crop((50, 0, 1270, 1040))
    base = crop_cover(foot_crop, S, S, anchor_x=0.46, anchor_y=0.72)
    canvas = cinema_grade(base, contrast=1.18, color=1.24, brightness=1.06, sharpness=1.35, warmth=0.05)

    # Top dark velvet gradient for punchy header + subtle bottom vignette
    canvas.alpha_composite(gradient_overlay((S, S), direction="top", color=(10, 7, 13), max_alpha=245, start=0.38, end=0.84))
    canvas.alpha_composite(gradient_overlay((S, S), direction="bottom", color=(10, 7, 13), max_alpha=205, start=0.74, end=1.0))
    canvas.alpha_composite(vignette_overlay((S, S), strength=95))

    # Top centered KiFFEURS wordmark + headline
    paste_wordmark(canvas, (S // 2, 46), height=96, align="center", with_foot=False)
    f_big = load_font(100, "bebas")
    draw_tracked_text(canvas, (S // 2, 162), "29 BLENDER JEWELS", f_big, (*GOLD_BRIGHT, 255), tracking=4.0, align="center")

    f_pill = load_font(23, "archivo_black")
    draw_pill(
        canvas,
        (S // 2, 278),
        "20 POLISHES · TOE RINGS · ANKLE CHAINS",
        f_pill,
        bg=(*CRIMSON, 240),
        border=(*GOLD_BRIGHT, 215),
        pad_x=26,
        pad_y=11,
        tracking=1.8,
        align="center",
    )

    # Floating real Blender 3D jewels cleanly tucked in dark flanks above the toes (zero overlap with rings)
    couronne = load_blender_jewel("couronne/f0032.png", 215, rotate_deg=-14)
    serpent = load_blender_jewel("serpent/f0026.png", 205, rotate_deg=18)
    paste_floating_jewel(canvas, couronne, (165, 425), glow_color=GOLD_BRIGHT, glow_alpha=75)
    paste_floating_jewel(canvas, serpent, (1035, 425), glow_color=GOLD, glow_alpha=70)

    # Bottom clean footer tag
    f_foot = load_font(25, "archivo_bold")
    draw_tracked_text(
        canvas,
        (S // 2, S - 68),
        "LUCIA · GTA VI PC · FOR THOSE WHO KNOW",
        f_foot,
        (246, 234, 214, 242),
        tracking=3.2,
        align="center",
    )

    return save_jpg_capped(canvas, OUT / "thumb_01_hero_1x1.jpg")


# ==============================================================================
# PACK 2 — THE MULTI-FRAME SHOWCASE (4K Barefoot Bride + 4 Real Blender Macros)
# ==============================================================================

def make_pack2_16x9() -> Path:
    W, H = 1920, 1080
    canvas = Image.new("RGBA", (W, H), (*OBSIDIAN, 255))

    # Left hero panel (60% width): 4K Barefoot Bride shot
    hero_w = 1140
    shot4k = Image.open(SHOT_4K).convert("RGB")
    left_img = crop_cover(shot4k, hero_w, H, anchor_x=0.38, anchor_y=0.56)
    left_img = cinema_grade(left_img, contrast=1.16, color=1.20, brightness=1.04, sharpness=1.30, warmth=0.05)
    left_img.alpha_composite(gradient_overlay((hero_w, H), direction="top", color=(10, 7, 13), max_alpha=225, start=0.52, end=0.96))
    left_img.alpha_composite(gradient_overlay((hero_w, H), direction="bottom", color=(10, 7, 13), max_alpha=210, start=0.72, end=1.0))
    left_img.alpha_composite(gradient_overlay((hero_w, H), direction="right", color=(10, 7, 13), max_alpha=165, start=0.82, end=1.0))
    canvas.alpha_composite(left_img, (0, 0))

    # Subtle radial warmth behind right showcase grid
    canvas.alpha_composite(radial_glow((W, H), (1530, 540), 480, CRIMSON_DARK, 85))
    canvas.alpha_composite(radial_glow((W, H), (1530, 260), 340, GOLD, 45))

    # Vertical gold divider accent
    div = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(div).rectangle((hero_w - 2, 0, hero_w + 2, H), fill=(*GOLD, 210))
    canvas.alpha_composite(div)

    # Right 2x2 grid of 4 REAL in-game macros of custom Blender jewels
    m_rings_red = cinema_grade(Image.open(CAP / "bij_4.jpg").crop((170, 120, 1340, 960)), contrast=1.18, color=1.24, sharpness=1.35)
    m_ank_heart = cinema_grade(Image.open(UI_PHOTOS / "ank_chaine_coeur.jpg"), contrast=1.16, color=1.22, sharpness=1.30)
    m_ank_charms = cinema_grade(Image.open(UI_PHOTOS / "ank_breloques.jpg"), contrast=1.16, color=1.22, sharpness=1.30)
    m_ank_cuff = cinema_grade(Image.open(UI_PHOTOS / "ank_manchette.jpg"), contrast=1.18, color=1.18, sharpness=1.30)

    f_cap = load_font(20, "archivo_black")
    pad = 26
    gx0 = hero_w + 30
    gw = (W - gx0 - 30 - pad) // 2
    gh = (H - 135 - 30 - pad) // 2
    gy0 = 128

    # Right panel mini-header
    f_rhead = load_font(28, "archivo_black")
    draw_tracked_text(
        canvas,
        (gx0 + (W - gx0 - 30) // 2, 48),
        "29 ORIGINAL BLENDER 3D JEWELS",
        f_rhead,
        (*GOLD_BRIGHT, 255),
        tracking=2.4,
        align="center",
    )
    f_rsub = load_font(19, "archivo_bold")
    draw_tracked_text(
        canvas,
        (gx0 + (W - gx0 - 30) // 2, 86),
        "23 TOE RINGS  ·  6 ANKLE CHAINS & CUFFS  ·  IN-GAME",
        f_rsub,
        (225, 215, 206, 225),
        tracking=2.0,
        align="center",
    )

    paste_framed_card(canvas, m_rings_red, (gx0, gy0, gx0 + gw, gy0 + gh), label="CUSTOM TOE RINGS", label_font=f_cap)
    paste_framed_card(canvas, m_ank_heart, (gx0 + gw + pad, gy0, gx0 + 2 * gw + pad, gy0 + gh), label="HEART CHAIN", label_font=f_cap)
    paste_framed_card(canvas, m_ank_charms, (gx0, gy0 + gh + pad, gx0 + gw, gy0 + 2 * gh + pad), label="GOLD CHARMS", label_font=f_cap)
    paste_framed_card(canvas, m_ank_cuff, (gx0 + gw + pad, gy0 + gh + pad, gx0 + 2 * gw + pad, gy0 + 2 * gh + pad), label="STUDDED CUFF", label_font=f_cap)

    # Left hero typography
    paste_wordmark(canvas, (62, 54), height=104, align="left", with_foot=True)
    f_h1 = load_font(86, "bebas")
    draw_tracked_text(canvas, (66, 226), "POLISH · RINGS · ANKLETS", f_h1, (255, 255, 255, 252), tracking=3.0)

    f_pill = load_font(24, "archivo_black")
    draw_pill(
        canvas,
        (66, H - 102),
        "20 POLISHES · 34 MANICURES · 13 LOOKS · ZERO JUDGMENT",
        f_pill,
        bg=(*CRIMSON, 238),
        border=(*GOLD_BRIGHT, 210),
        pad_x=26,
        pad_y=12,
        tracking=1.5,
    )

    return save_jpg_capped(canvas, OUT / "thumb_02_showcase_16x9.jpg")


def make_pack2_1x1() -> Path:
    S = 1200
    canvas = Image.new("RGBA", (S, S), (*OBSIDIAN, 255))

    # Top 62%: 4K Barefoot Bride cropped tightly on Lucia's bare feet & heart anklet
    top_h = 748
    shot4k = Image.open(SHOT_4K).convert("RGB")
    top_img = crop_cover(shot4k, S, top_h, anchor_x=0.38, anchor_y=0.62)
    top_img = cinema_grade(top_img, contrast=1.17, color=1.22, brightness=1.04, sharpness=1.30, warmth=0.05)
    top_img.alpha_composite(gradient_overlay((S, top_h), direction="top", color=(10, 7, 13), max_alpha=230, start=0.45, end=0.95))
    top_img.alpha_composite(gradient_overlay((S, top_h), direction="bottom", color=(10, 7, 13), max_alpha=155, start=0.80, end=1.0))
    canvas.alpha_composite(top_img, (0, 0))

    # Gold horizontal divider
    div = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(div).rectangle((0, top_h - 2, S, top_h + 2), fill=(*GOLD, 220))
    canvas.alpha_composite(div)

    # Bottom triptych of 3 real in-game Blender jewel macros
    m1 = cinema_grade(Image.open(CAP / "bij_4.jpg").crop((170, 120, 1340, 960)), contrast=1.18, color=1.24, sharpness=1.35)
    m2 = cinema_grade(Image.open(UI_PHOTOS / "ank_chaine_coeur.jpg"), contrast=1.16, color=1.22, sharpness=1.30)
    m3 = cinema_grade(Image.open(UI_PHOTOS / "ank_breloques.jpg"), contrast=1.16, color=1.22, sharpness=1.30)

    pad = 22
    margin = 26
    cw = (S - 2 * margin - 2 * pad) // 3
    y0 = top_h + 28
    y1 = S - 26
    f_cap = load_font(18, "archivo_black")
    paste_framed_card(canvas, m1, (margin, y0, margin + cw, y1), radius=16, label="TOE RINGS", label_font=f_cap)
    paste_framed_card(canvas, m2, (margin + cw + pad, y0, margin + 2 * cw + pad, y1), radius=16, label="HEART CHAIN", label_font=f_cap)
    paste_framed_card(canvas, m3, (margin + 2 * (cw + pad), y0, margin + 3 * cw + 2 * pad, y1), radius=16, label="GOLD CHARMS", label_font=f_cap)

    # Center bridge pill over the divider line
    f_bridge = load_font(22, "archivo_black")
    draw_pill(
        canvas,
        (S // 2, top_h - 24),
        "29 ORIGINAL BLENDER 3D JEWELS · IN-GAME",
        f_bridge,
        bg=(14, 10, 18, 245),
        border=(*GOLD_BRIGHT, 235),
        text_color=(*GOLD_BRIGHT, 255),
        pad_x=28,
        pad_y=10,
        tracking=2.0,
        align="center",
    )

    # Top branding
    paste_wordmark(canvas, (S // 2, 42), height=92, align="center", with_foot=True)
    f_sub = load_font(44, "bebas")
    draw_tracked_text(
        canvas,
        (S // 2, 184),
        "POLISH  ·  TOE RINGS  ·  ANKLE CHAINS  ·  LUCIA GTA VI",
        f_sub,
        (255, 252, 245, 248),
        tracking=3.0,
        align="center",
    )

    return save_jpg_capped(canvas, OUT / "thumb_02_showcase_1x1.jpg")


# ==============================================================================
# PACK 3 — DARK BOUDOIR / NOIR & GOLD (Studded Cuff + Loupe Macro + 3D Crown)
# ==============================================================================

def make_pack3_16x9() -> Path:
    W, H = 1920, 1080
    # Base: j_1.jpg framed cleanly so both bare feet + studded Blender cuff sit on the left half
    raw = Image.open(CAP / "j_1.jpg").convert("RGB").crop((0, 0, 1850, 1080))
    base = crop_cover(raw, W, H, anchor_x=0.22, anchor_y=0.62)
    canvas = cinema_grade(base, contrast=1.24, color=1.18, brightness=1.14, sharpness=1.35, warmth=0.04)

    # Dramatic dark noir-velvet framing on right & top
    canvas.alpha_composite(gradient_overlay((W, H), direction="right", color=(9, 7, 12), max_alpha=246, start=0.38, end=0.76))
    canvas.alpha_composite(gradient_overlay((W, H), direction="top", color=(9, 7, 12), max_alpha=145, start=0.74, end=1.0))
    canvas.alpha_composite(vignette_overlay((W, H), strength=125))
    canvas.alpha_composite(radial_glow((W, H), (1460, 560), 420, CRIMSON, 60))

    # Loupe 1: Latex Black polish + Beating Heart Blender ring (real macro from an5.jpg)
    latex_heart = cinema_grade(crop_grid_tile(CAP / "an5.jpg", 4, 3, 1, 2, strip_top=36), contrast=1.20, color=1.26, brightness=1.08, sharpness=1.35)
    # Loupe 2: Crown gold Blender ring centered in-game macro (real 480x480 from companion/ui/photos/ring_couronne.jpg)
    gold_crown = cinema_grade(Image.open(UI_PHOTOS / "ring_couronne.jpg"), contrast=1.18, color=1.22, brightness=1.06, sharpness=1.35)

    # Position loupes cleanly with callout line pointing directly to the studded Blender cuff on Lucia's ankle
    paste_loupe_circle(
        canvas,
        latex_heart,
        center=(1215, 765),
        diameter=325,
        pointer_to=None,
        caption="LATEX + HEART",
    )
    paste_loupe_circle(
        canvas,
        gold_crown,
        center=(1635, 765),
        diameter=325,
        pointer_to=None,
        caption="GOLD CROWN",
    )

    # Right-aligned editorial header stack with generous right margin (zero clipping, zero overlap!)
    rx = 1845
    # Floating 3D Blender Crown positioned cleanly to the LEFT of the KiFFEURS wordmark
    couronne3d = load_blender_jewel("couronne/f0032.png", 175, rotate_deg=-14)
    paste_floating_jewel(canvas, couronne3d, (1120, 122), glow_color=GOLD_BRIGHT, glow_alpha=75)

    paste_wordmark(canvas, (rx, 66), height=110, align="right")
    f_h1 = load_font(114, "bebas")
    draw_tracked_text(canvas, (rx, 202), "FOR THOSE WHO KNOW", f_h1, (*GOLD_BRIGHT, 255), tracking=3.5, align="right")

    f_sub = load_font(29, "archivo_black")
    draw_tracked_text(canvas, (rx, 340), "29 BLENDER JEWELS  ·  20 POLISHES  ·  F11 + APP", f_sub, (250, 244, 238, 245), tracking=1.4, align="right")

    f_pill = load_font(23, "archivo_black")
    draw_pill(
        canvas,
        (rx, 404),
        "NO KINKSHAME · ZERO SAVE POLLUTION · 4K DLSS 5",
        f_pill,
        bg=(*CRIMSON, 240),
        border=(*GOLD_BRIGHT, 210),
        pad_x=26,
        pad_y=12,
        tracking=1.5,
        align="right",
    )

    # Bottom-left discreet label for the real in-game Blender studded cuff
    f_tag = load_font(22, "archivo_bold")
    draw_pill(
        canvas,
        (56, H - 90),
        "BLENDER STUDDED CUFF · IN-GAME",
        f_tag,
        bg=(12, 9, 16, 218),
        border=(*GOLD, 195),
        text_color=(244, 234, 218, 245),
        pad_x=20,
        pad_y=10,
        tracking=1.8,
    )

    return save_jpg_capped(canvas, OUT / "thumb_03_boudoir_16x9.jpg")


def make_pack3_1x1() -> Path:
    S = 1200
    raw = Image.open(CAP / "j_1.jpg").convert("RGB").crop((130, 40, 1260, 1060))
    base = crop_cover(raw, S, S, anchor_x=0.44, anchor_y=0.58)
    canvas = cinema_grade(base, contrast=1.24, color=1.20, brightness=1.15, sharpness=1.35, warmth=0.04)

    canvas.alpha_composite(gradient_overlay((S, S), direction="top", color=(9, 7, 12), max_alpha=246, start=0.36, end=0.84))
    canvas.alpha_composite(gradient_overlay((S, S), direction="bottom", color=(9, 7, 12), max_alpha=220, start=0.74, end=1.0))
    canvas.alpha_composite(vignette_overlay((S, S), strength=115))
    canvas.alpha_composite(radial_glow((S, S), (S // 2, 220), 380, CRIMSON, 65))

    # Top branding
    paste_wordmark(canvas, (S // 2, 46), height=96, align="center")
    f_h1 = load_font(98, "bebas")
    draw_tracked_text(canvas, (S // 2, 164), "FOR THOSE WHO KNOW", f_h1, (*GOLD_BRIGHT, 255), tracking=4.0, align="center")

    f_pill = load_font(23, "archivo_black")
    draw_pill(
        canvas,
        (S // 2, 282),
        "29 BLENDER JEWELS · 20 POLISHES · ZERO JUDGMENT",
        f_pill,
        bg=(*CRIMSON, 240),
        border=(*GOLD_BRIGHT, 215),
        pad_x=24,
        pad_y=11,
        tracking=1.5,
        align="center",
    )

    # Two macro loupes flanking the bottom-left and bottom-right of the studded-cuff leg
    latex_heart = cinema_grade(crop_grid_tile(CAP / "an5.jpg", 4, 3, 1, 2, strip_top=36), contrast=1.20, color=1.26, brightness=1.08, sharpness=1.35)
    ank_payal = cinema_grade(Image.open(UI_PHOTOS / "ank_payal.jpg"), contrast=1.18, color=1.20, sharpness=1.32)

    paste_loupe_circle(canvas, latex_heart, center=(225, 865), diameter=295, caption="LATEX + HEART")
    paste_loupe_circle(canvas, ank_payal, center=(975, 865), diameter=295, caption="22-BELL PAYAL")

    # Floating real 3D Crown cleanly in the empty top-left shadow flank (zero overlap with studded cuff!)
    couronne3d = load_blender_jewel("couronne/f0032.png", 190, rotate_deg=-14)
    paste_floating_jewel(canvas, couronne3d, (175, 455), glow_color=GOLD_BRIGHT, glow_alpha=75)

    # Bottom subtle signature
    f_foot = load_font(24, "archivo_bold")
    draw_tracked_text(
        canvas,
        (S // 2, S - 64),
        "F11 IN-GAME DRAWER  ·  TAURI DESKTOP APP  ·  GTA VI",
        f_foot,
        (244, 232, 214, 242),
        tracking=2.6,
        align="center",
    )

    return save_jpg_capped(canvas, OUT / "thumb_03_boudoir_1x1.jpg")


def build_overview_sheet(paths: list[Path]) -> Path:
    # 3 rows (pack 1, 2, 3), left 16:9 (960x540), right 1:1 (540x540)
    sheet = Image.new("RGB", (960 + 540 + 60, 540 * 3 + 80), (14, 12, 18))
    for row in range(3):
        p16 = Image.open(paths[row * 2]).resize((960, 540), Image.Resampling.LANCZOS)
        p1 = Image.open(paths[row * 2 + 1]).resize((540, 540), Image.Resampling.LANCZOS)
        y = 20 + row * (540 + 20)
        sheet.paste(p16, (20, y))
        sheet.paste(p1, (960 + 40, y))
    out = OUT / "_planche_miniatures.jpg"
    sheet.save(out, quality=90, optimize=True)
    print(f"[ok] Overview sheet -> {out}")
    return out


def main() -> None:
    paths = [
        make_pack1_16x9(),
        make_pack1_1x1(),
        make_pack2_16x9(),
        make_pack2_1x1(),
        make_pack3_16x9(),
        make_pack3_1x1(),
    ]
    build_overview_sheet(paths)


if __name__ == "__main__":
    main()
