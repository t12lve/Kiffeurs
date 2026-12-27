# SPDX-License-Identifier: GPL-3.0-or-later
"""Assemble pro 16:9 (1920x1080) and 1:1 (1200x1200) Harsh-Flash thumbnails for KiFFEURS
built from Claude's latest captures (12:21-12:27) enhanced with Nano Banana "Harsh Flash / flash trop pres".

Raw clean Harsh-Flash photos copied into:  promo/harsh_flash/
Pro 16:9 & 1:1 thumbnails saved into:      promo/miniatures_flash/
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(r"d:\Kiffeur")
sys.path.insert(0, str(ROOT / "outils"))
import miniatures as M

BRAIN = Path(r"C:\Users\t12lve\.gemini\antigravity\brain\6e4a5603-6bf1-4403-b547-29c627001f4a")
OUT_FLASH = ROOT / "promo" / "harsh_flash"
OUT_THUMBS = ROOT / "promo" / "miniatures_flash"
DOCS_ASSETS = ROOT / "docs" / "assets"

NANO_SOURCES = {
    "boudoir_16x9": BRAIN / "boudoir_harsh_flash_16x9_1798371466626.jpg",
    "captive_1x1": BRAIN / "look_captive_flash_1798371456620.jpg",
    "clochettes_1x1": BRAIN / "look_clochettes_harsh_flash_1798371587230.jpg",
    "reine_16x9": BRAIN / "flash_too_close_editorial_1798371283058.jpg",
}


def load_doc_jewel(name: str, target_size: int, rotate_deg: float = 0.0) -> Image.Image:
    im = Image.open(DOCS_ASSETS / name).convert("RGBA")
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    if rotate_deg:
        im = im.rotate(rotate_deg, resample=Image.Resampling.BICUBIC, expand=True)
    im.thumbnail((target_size, target_size), Image.Resampling.LANCZOS)
    rgb = ImageEnhance.Contrast(im.convert("RGB")).enhance(1.16)
    rgb = ImageEnhance.Color(rgb).enhance(1.18)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.1, percent=85, threshold=2))
    out = rgb.convert("RGBA")
    out.putalpha(im.split()[3])
    return out


def stage_nano_harsh_flash() -> dict[str, Path]:
    OUT_FLASH.mkdir(parents=True, exist_ok=True)
    mapping = {
        "boudoir_16x9": OUT_FLASH / "nano_harsh_01_boudoir_16x9.jpg",
        "captive_1x1": OUT_FLASH / "nano_harsh_02_captive_1x1.jpg",
        "clochettes_1x1": OUT_FLASH / "nano_harsh_03_clochettes_1x1.jpg",
        "reine_16x9": OUT_FLASH / "nano_harsh_04_reine_16x9.jpg",
    }
    for key, dst in mapping.items():
        src = NANO_SOURCES[key]
        if src.exists():
            shutil.copy2(src, dst)
            im = Image.open(dst)
            print(f"[ok] Staged {dst.name:34s} {im.size[0]}x{im.size[1]} ({dst.stat().st_size/1024:.1f} KB)")
    return mapping


def subtle_flash_punch(im: Image.Image) -> Image.Image:
    """Keep Nano Banana's authentic harsh-flash grading while adding crisp micro-sharpness."""
    rgb = im.convert("RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.06)
    rgb = ImageEnhance.Color(rgb).enhance(1.06)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.1, percent=55, threshold=2))
    return rgb.convert("RGBA")


# ==============================================================================
# PACK 1 — BOUDOIR HARSH FLASH (16:9 + 1:1)
# ==============================================================================

def make_pack1_16x9(srcs: dict[str, Path]) -> Path:
    W, H = 1920, 1080
    raw = Image.open(srcs["boudoir_16x9"]).convert("RGB")
    canvas = subtle_flash_punch(M.crop_cover(raw, W, H, anchor_x=0.45, anchor_y=0.50))

    # Enhance dark falloff on the right side for ultra-clean text & showcase cards
    canvas.alpha_composite(M.gradient_overlay((W, H), direction="right", color=(8, 6, 11), max_alpha=240, start=0.46, end=0.78))
    canvas.alpha_composite(M.gradient_overlay((W, H), direction="top", color=(8, 6, 11), max_alpha=135, start=0.76, end=1.0))
    canvas.alpha_composite(M.vignette_overlay((W, H), strength=95))
    canvas.alpha_composite(M.radial_glow((W, H), (1470, 270), 340, M.CRIMSON, 56))

    # Top-left discreet flash editorial tag
    f_cam = M.load_font(22, "archivo_bold")
    M.draw_pill(
        canvas,
        (56, 50),
        "35MM DIRECT FLASH · LUCIA · GTA VI",
        f_cam,
        bg=(10, 8, 14, 210),
        border=(*M.GOLD, 195),
        text_color=(248, 240, 228, 248),
        pad_x=22,
        pad_y=10,
        tracking=2.0,
    )

    # Right hero typography stack
    rx = 1852
    M.paste_wordmark(canvas, (rx, 58), height=114, align="right")
    f_h1 = M.load_font(118, "bebas")
    M.draw_tracked_text(canvas, (rx, 196), "29 BLENDER JEWELS", f_h1, (*M.GOLD_BRIGHT, 255), tracking=3.5, align="right")

    f_pill = M.load_font(24, "archivo_black")
    M.draw_pill(
        canvas,
        (rx, 334),
        "FOR THOSE WHO KNOW · 20 POLISHES · 13 LOOKS",
        f_pill,
        bg=(*M.CRIMSON, 242),
        border=(*M.GOLD_BRIGHT, 220),
        pad_x=26,
        pad_y=12,
        tracking=1.5,
        align="right",
    )

    # Two Harsh-Flash Blender showcase cards bottom-right (Captive + Clochettes)
    c_im = subtle_flash_punch(Image.open(srcs["captive_1x1"]))
    cl_im = subtle_flash_punch(Image.open(srcs["clochettes_1x1"]))
    cw, ch, gap = 330, 350, 26
    x0 = rx - (2 * cw + gap)
    y0 = 456
    f_cap = M.load_font(20, "archivo_black")
    M.paste_framed_card(canvas, c_im, (x0, y0, x0 + cw, y0 + ch), radius=20, label="CAPTIVE · STUDDED CUFF", label_font=f_cap)
    M.paste_framed_card(canvas, cl_im, (x0 + cw + gap, y0, x0 + 2 * cw + gap, y0 + ch), radius=20, label="JINGLE · 22-BELL PAYAL", label_font=f_cap)

    # Floating real Blender 3D Crown + Heart bottom-right below cards
    couronne3d = load_doc_jewel("jewel-couronne.png", 175, rotate_deg=-10)
    coeur3d = load_doc_jewel("jewel-coeur.png", 155, rotate_deg=12)
    M.paste_floating_jewel(canvas, couronne3d, (x0 + 95, 925), glow_color=M.GOLD_BRIGHT, glow_alpha=72)
    M.paste_floating_jewel(canvas, coeur3d, (x0 + 255, 932), glow_color=M.CRIMSON, glow_alpha=65)

    f_micro = M.load_font(23, "archivo_black")
    M.draw_tracked_text(canvas, (rx, 892), "F11 IN-GAME + TAURI APP", f_micro, (255, 250, 242, 248), tracking=2.2, align="right")
    f_micro2 = M.load_font(20, "archivo_bold")
    M.draw_tracked_text(canvas, (rx, 936), "ZERO SAVE POLLUTION · 4K DLSS 5", f_micro2, (226, 210, 186, 232), tracking=2.2, align="right")

    return M.save_jpg_capped(canvas, OUT_THUMBS / "flash_01_boudoir_16x9.jpg")


def make_pack1_1x1(srcs: dict[str, Path]) -> Path:
    S = 1200
    raw = Image.open(srcs["boudoir_16x9"]).convert("RGB")
    # Tight square framing centering BOTH feet + heart anklet + heart toe ring
    sq = M.crop_cover(raw, S, S, anchor_x=0.33, anchor_y=0.58)
    canvas = subtle_flash_punch(sq)

    canvas.alpha_composite(M.gradient_overlay((S, S), direction="top", color=(8, 6, 11), max_alpha=240, start=0.44, end=0.88))
    canvas.alpha_composite(M.gradient_overlay((S, S), direction="bottom", color=(8, 6, 11), max_alpha=205, start=0.76, end=1.0))
    canvas.alpha_composite(M.vignette_overlay((S, S), strength=95))

    M.paste_wordmark(canvas, (S // 2, 42), height=96, align="center")
    f_h1 = M.load_font(102, "bebas")
    M.draw_tracked_text(canvas, (S // 2, 158), "29 BLENDER JEWELS", f_h1, (*M.GOLD_BRIGHT, 255), tracking=4.0, align="center")

    f_pill = M.load_font(22, "archivo_black")
    M.draw_pill(
        canvas,
        (S // 2, 276),
        "20 POLISHES · TOE RINGS · ANKLE CHAINS",
        f_pill,
        bg=(*M.CRIMSON, 242),
        border=(*M.GOLD_BRIGHT, 215),
        pad_x=24,
        pad_y=11,
        tracking=1.6,
        align="center",
    )

    # Real 3D Blender Crown & Heart cleanly placed in pure dark negative space (zero overlap on feet)
    couronne3d = load_doc_jewel("jewel-couronne.png", 185, rotate_deg=-10)
    coeur3d = load_doc_jewel("jewel-coeur.png", 165, rotate_deg=14)
    M.paste_floating_jewel(canvas, couronne3d, (175, 920), glow_color=M.GOLD_BRIGHT, glow_alpha=72)
    M.paste_floating_jewel(canvas, coeur3d, (1030, 440), glow_color=M.CRIMSON, glow_alpha=68)

    f_foot = M.load_font(24, "archivo_bold")
    M.draw_tracked_text(
        canvas,
        (S // 2, S - 64),
        "FOR THOSE WHO KNOW · LUCIA GTA VI",
        f_foot,
        (246, 236, 222, 245),
        tracking=2.8,
        align="center",
    )
    return M.save_jpg_capped(canvas, OUT_THUMBS / "flash_01_boudoir_1x1.jpg")


# ==============================================================================
# PACK 2 — HARSH FLASH TRIPTYCH (16:9) + CAPTIVE NOIR FLASH (1:1)
# ==============================================================================

def make_pack2_16x9(srcs: dict[str, Path]) -> Path:
    W, H = 1920, 1080
    canvas = Image.new("RGBA", (W, H), (*M.OBSIDIAN, 255))

    panels = [
        (srcs["boudoir_16x9"], 0.34, 0.56, "BOUDOIR", "HEART CHAIN · HEART RING"),
        (srcs["captive_1x1"], 0.56, 0.54, "THE CAPTIVE", "STUDDED CUFF · CAGE RING"),
        (srcs["clochettes_1x1"], 0.55, 0.54, "JINGLE", "22-BELL PAYAL · GOLD POLISH"),
    ]
    pw = W // 3
    for idx, (path, ax, ay, title, sub) in enumerate(panels):
        im = subtle_flash_punch(M.crop_cover(Image.open(path), pw, H, anchor_x=ax, anchor_y=ay))
        im.alpha_composite(M.gradient_overlay((pw, H), direction="top", color=(8, 6, 11), max_alpha=235, start=0.58, end=0.96))
        im.alpha_composite(M.gradient_overlay((pw, H), direction="bottom", color=(8, 6, 11), max_alpha=230, start=0.74, end=1.0))
        canvas.alpha_composite(im, (idx * pw, 0))

        cx = idx * pw + pw // 2
        f_pt = M.load_font(40, "bebas")
        f_ps = M.load_font(19, "archivo_bold")
        M.draw_tracked_text(canvas, (cx, H - 118), title, f_pt, (*M.GOLD_BRIGHT, 255), tracking=3.5, align="center")
        M.draw_tracked_text(canvas, (cx, H - 64), sub, f_ps, (242, 234, 224, 240), tracking=2.0, align="center")

    div = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(div)
    for x in (pw, 2 * pw):
        dd.rectangle((x - 2, 0, x + 2, H), fill=(*M.GOLD, 220))
    canvas.alpha_composite(div)

    M.paste_wordmark(canvas, (W // 2, 34), height=96, align="center", with_foot=True)
    f_h1 = M.load_font(62, "bebas")
    M.draw_tracked_text(
        canvas,
        (W // 2, 184),
        "29 ORIGINAL BLENDER JEWELS  ·  20 POLISHES  ·  FOR THOSE WHO KNOW",
        f_h1,
        (255, 252, 246, 252),
        tracking=3.4,
        align="center",
    )
    return M.save_jpg_capped(canvas, OUT_THUMBS / "flash_02_triptych_16x9.jpg")


def make_pack2_1x1(srcs: dict[str, Path]) -> Path:
    S = 1200
    canvas = subtle_flash_punch(M.crop_cover(Image.open(srcs["captive_1x1"]), S, S, anchor_x=0.52, anchor_y=0.52))

    canvas.alpha_composite(M.gradient_overlay((S, S), direction="top", color=(8, 6, 11), max_alpha=240, start=0.44, end=0.88))
    canvas.alpha_composite(M.gradient_overlay((S, S), direction="bottom", color=(8, 6, 11), max_alpha=220, start=0.74, end=1.0))
    canvas.alpha_composite(M.vignette_overlay((S, S), strength=95))

    M.paste_wordmark(canvas, (S // 2, 42), height=96, align="center")
    f_h1 = M.load_font(98, "bebas")
    M.draw_tracked_text(canvas, (S // 2, 160), "FOR THOSE WHO KNOW", f_h1, (*M.GOLD_BRIGHT, 255), tracking=4.0, align="center")

    f_pill = M.load_font(22, "archivo_black")
    M.draw_pill(
        canvas,
        (S // 2, 276),
        "29 BLENDER JEWELS · 20 POLISHES · ZERO JUDGMENT",
        f_pill,
        bg=(*M.CRIMSON, 242),
        border=(*M.GOLD_BRIGHT, 215),
        pad_x=24,
        pad_y=11,
        tracking=1.5,
        align="center",
    )

    # Bottom-left & bottom-right Harsh Flash medallions (Boudoir + Payal)
    b_sq = M.crop_cover(Image.open(srcs["boudoir_16x9"]), 500, 500, anchor_x=0.38, anchor_y=0.62)
    cl_sq = Image.open(srcs["clochettes_1x1"])
    M.paste_loupe_circle(canvas, b_sq, center=(205, 885), diameter=280, caption="BOUDOIR")
    M.paste_loupe_circle(canvas, cl_sq, center=(995, 885), diameter=280, caption="22-BELL PAYAL")

    f_foot = M.load_font(23, "archivo_bold")
    M.draw_tracked_text(
        canvas,
        (S // 2, S - 60),
        "LUCIA · GTA VI PC · F11 + COMPANION APP",
        f_foot,
        (246, 236, 222, 245),
        tracking=2.6,
        align="center",
    )
    return M.save_jpg_capped(canvas, OUT_THUMBS / "flash_02_captive_1x1.jpg")


# ==============================================================================
# PACK 3 — REINE DES GLACES / TRIO FLASH (16:9) + CLOCHETTES PAYAL FLASH (1:1)
# ==============================================================================

def make_pack3_16x9(srcs: dict[str, Path]) -> Path:
    W, H = 1920, 1080
    raw = Image.open(srcs["reine_16x9"]).convert("RGB")
    canvas = subtle_flash_punch(M.crop_cover(raw, W, H, anchor_x=0.42, anchor_y=0.52))

    canvas.alpha_composite(M.gradient_overlay((W, H), direction="right", color=(8, 6, 11), max_alpha=242, start=0.45, end=0.77))
    canvas.alpha_composite(M.vignette_overlay((W, H), strength=105))
    canvas.alpha_composite(M.radial_glow((W, H), (1470, 260), 340, M.CRIMSON, 56))

    rx = 1852
    M.paste_wordmark(canvas, (rx, 56), height=112, align="right")
    f_h1 = M.load_font(112, "bebas")
    M.draw_tracked_text(canvas, (rx, 190), "POLISH · RINGS · ANKLETS", f_h1, (*M.GOLD_BRIGHT, 255), tracking=3.2, align="right")

    f_pill = M.load_font(23, "archivo_black")
    M.draw_pill(
        canvas,
        (rx, 326),
        "29 BLENDER JEWELS · 34 MANICURES · ZERO JUDGMENT",
        f_pill,
        bg=(*M.CRIMSON, 242),
        border=(*M.GOLD_BRIGHT, 220),
        pad_x=26,
        pad_y=12,
        tracking=1.5,
        align="right",
    )

    # 3 Harsh-Flash cards across right half
    b_sq = subtle_flash_punch(M.crop_cover(Image.open(srcs["boudoir_16x9"]), 500, 600, anchor_x=0.38, anchor_y=0.58))
    c_im = subtle_flash_punch(Image.open(srcs["captive_1x1"]))
    cl_im = subtle_flash_punch(Image.open(srcs["clochettes_1x1"]))

    cw, ch, gap = 268, 345, 22
    x0 = rx - (3 * cw + 2 * gap)
    y0 = 445
    f_cap = M.load_font(19, "archivo_black")
    M.paste_framed_card(canvas, b_sq, (x0, y0, x0 + cw, y0 + ch), radius=18, label="BOUDOIR", label_font=f_cap)
    M.paste_framed_card(canvas, c_im, (x0 + cw + gap, y0, x0 + 2 * cw + gap, y0 + ch), radius=18, label="THE CAPTIVE", label_font=f_cap)
    M.paste_framed_card(canvas, cl_im, (x0 + 2 * (cw + gap), y0, x0 + 3 * cw + 2 * gap, y0 + ch), radius=18, label="JINGLE PAYAL", label_font=f_cap)

    f_micro = M.load_font(24, "archivo_black")
    M.draw_tracked_text(canvas, (rx, 865), "FOR THOSE WHO KNOW · LUCIA GTA VI", f_micro, (255, 250, 242, 248), tracking=2.2, align="right")
    f_micro2 = M.load_font(20, "archivo_bold")
    M.draw_tracked_text(canvas, (rx, 912), "F11 IN-GAME DRAWER · TAURI APP · SHUTTERSIX 4K", f_micro2, (226, 210, 186, 232), tracking=2.2, align="right")

    return M.save_jpg_capped(canvas, OUT_THUMBS / "flash_03_reine_16x9.jpg")


def make_pack3_1x1(srcs: dict[str, Path]) -> Path:
    S = 1200
    canvas = subtle_flash_punch(M.crop_cover(Image.open(srcs["clochettes_1x1"]), S, S, anchor_x=0.52, anchor_y=0.52))

    canvas.alpha_composite(M.gradient_overlay((S, S), direction="top", color=(8, 6, 11), max_alpha=240, start=0.44, end=0.88))
    canvas.alpha_composite(M.gradient_overlay((S, S), direction="bottom", color=(8, 6, 11), max_alpha=205, start=0.76, end=1.0))
    canvas.alpha_composite(M.vignette_overlay((S, S), strength=95))

    M.paste_wordmark(canvas, (S // 2, 42), height=96, align="center")
    f_h1 = M.load_font(102, "bebas")
    M.draw_tracked_text(canvas, (S // 2, 158), "29 CUSTOM JEWELS", f_h1, (*M.GOLD_BRIGHT, 255), tracking=4.0, align="center")

    f_pill = M.load_font(22, "archivo_black")
    M.draw_pill(
        canvas,
        (S // 2, 276),
        "22-BELL PAYAL · GOLD POLISH · BLENDER 3D",
        f_pill,
        bg=(*M.CRIMSON, 242),
        border=(*M.GOLD_BRIGHT, 215),
        pad_x=24,
        pad_y=11,
        tracking=1.5,
        align="center",
    )

    # Place 3D Crown cleanly on the empty concrete lower-left corner (zero overlap on rear foot)
    couronne3d = load_doc_jewel("jewel-couronne.png", 190, rotate_deg=-10)
    M.paste_floating_jewel(canvas, couronne3d, (185, 925), glow_color=M.GOLD_BRIGHT, glow_alpha=72)

    f_foot = M.load_font(24, "archivo_bold")
    M.draw_tracked_text(
        canvas,
        (S // 2, S - 64),
        "FOR THOSE WHO KNOW · LUCIA GTA VI",
        f_foot,
        (246, 236, 222, 245),
        tracking=2.8,
        align="center",
    )
    return M.save_jpg_capped(canvas, OUT_THUMBS / "flash_03_clochettes_1x1.jpg")


def build_sheet(paths: list[Path]) -> Path:
    sheet = Image.new("RGB", (960 + 540 + 60, 540 * 3 + 80), (12, 10, 16))
    for row in range(3):
        p16 = Image.open(paths[row * 2]).resize((960, 540), Image.Resampling.LANCZOS)
        p1 = Image.open(paths[row * 2 + 1]).resize((540, 540), Image.Resampling.LANCZOS)
        y = 20 + row * (540 + 20)
        sheet.paste(p16, (20, y))
        sheet.paste(p1, (960 + 40, y))
    out = OUT_THUMBS / "_planche_flash.jpg"
    sheet.save(out, quality=91, optimize=True)
    print(f"[ok] Overview sheet -> {out}")
    return out


def main() -> None:
    srcs = stage_nano_harsh_flash()
    paths = [
        make_pack1_16x9(srcs),
        make_pack1_1x1(srcs),
        make_pack2_16x9(srcs),
        make_pack2_1x1(srcs),
        make_pack3_16x9(srcs),
        make_pack3_1x1(srcs),
    ]
    build_sheet(paths)


if __name__ == "__main__":
    main()
