# SPDX-License-Identifier: GPL-3.0-or-later
"""Generate the 10 canonical 1600x900 promo shots for KiFFEURS (ShutterSix promo style):
  - promo/hook/01..10.jpg   : With punchy two-tone Bebas Neue headlines + subtle bottom-left KiFFEURS watermark
                              (ready for gta6-mods.fr, gta6mods.site, ViceMods, LibertyCity, gta6modding, gtaviki, gta6repo, Reddit, X, Discord)
  - promo/clean/01..10.jpg  : Same compositions WITHOUT big headline + subtle watermark
                              (ready for GitHub README, GitHub Pages, clean galleries)
  - promo/planche.jpg       : 5x2 contact sheet of all 10 hook promo shots

Built from newest captures, Blender 3D studio sheet, Windows installer & Nano Banana Harsh-Flash edits.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(r"d:\Kiffeur")
sys.path.insert(0, str(ROOT / "outils"))
import miniatures as M
import watermark as WM

BRAIN = Path(r"C:\Users\t12lve\.gemini\antigravity\brain\6e4a5603-6bf1-4403-b547-29c627001f4a")
FLASH_DIR = ROOT / "promo" / "harsh_flash"
HOOK_DIR = ROOT / "promo" / "hook"
CLEAN_DIR = ROOT / "promo" / "clean"
DOCS_ASSETS = ROOT / "docs" / "assets"
CAP = ROOT / "essai" / "captures"

W, H = 1600, 900
WHITE = (255, 255, 255, 255)
GOLD_TXT = (252, 224, 148, 255)
CRIMSON_TXT = (232, 46, 98, 255)
SUB_TXT = (242, 236, 228, 245)


def stage_bij5_flash() -> Path:
    src = BRAIN / "bij_5_harsh_flash_16x9_1798373410511.jpg"
    dst = FLASH_DIR / "nano_harsh_05_bij5_16x9.jpg"
    if src.exists():
        shutil.copy2(src, dst)
    return dst


def crisp(im: Image.Image, contrast: float = 1.06, color: float = 1.07, sharp: int = 55) -> Image.Image:
    rgb = im.convert("RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(contrast)
    rgb = ImageEnhance.Color(rgb).enhance(color)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.1, percent=sharp, threshold=2))
    return rgb.convert("RGBA")


def apply_optical_harsh_flash(
    im: Image.Image,
    center: tuple[float, float] = (0.48, 0.56),
    gain: float = 1.72,
    radius: float = 0.50,
    floor: float = 0.14,
    seed: int = 77,
) -> Image.Image:
    rgb = im.convert("RGB")
    arr = np.asarray(rgb, dtype=np.float32) / 255.0
    h, w, _ = arr.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx = (xx - center[0] * w) / (max(w, h) * radius)
    dy = (yy - center[1] * h) / (max(w, h) * radius * 0.9)
    cone = (floor + (gain - floor) / np.power(1.0 + 1.55 * (dx * dx + dy * dy), 1.35))[..., None]
    lin = np.power(np.clip(arr, 0.0, 1.0), 2.2) * cone
    tm = np.clip((lin / (1.0 + 0.35 * lin)) * 1.24, 0.0, 1.0)
    srgb = np.power(tm, 1.0 / 2.2)
    srgb = np.clip((srgb - 0.5) * 1.28 + 0.5, 0.0, 1.0)
    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 4.5 / 255.0, size=(h, w, 1)).astype(np.float32)
    out = Image.fromarray(np.clip((srgb + grain) * 255.0, 0, 255).astype(np.uint8), mode="RGB")
    return crisp(out, contrast=1.08, color=1.10, sharp=65)


def add_subtle_watermark(im: Image.Image) -> Image.Image:
    """ShutterSix-style discreet bottom-left brand signature (no corner clutter)."""
    out = im.copy().convert("RGBA")
    sig = WM.build_signature_overlay(out.size, position="bottom-left", tagline="")
    # Keep signature sleek (~88% opacity, compact footprint)
    r, g, b, a = sig.split()
    sig = Image.merge("RGBA", (r, g, b, a.point(lambda v: round(v * 0.92))))
    out.alpha_composite(sig)
    return out


def save_pair(clean_canvas: Image.Image, hook_canvas: Image.Image, filename: str) -> tuple[Path, Path]:
    c = add_subtle_watermark(clean_canvas)
    h = add_subtle_watermark(hook_canvas)
    p_clean = M.save_jpg_capped(c, CLEAN_DIR / filename, max_bytes=1_400_000, quality=93)
    p_hook = M.save_jpg_capped(h, HOOK_DIR / filename, max_bytes=1_400_000, quality=93)
    return p_clean, p_hook


def draw_two_line_hook(
    canvas: Image.Image,
    pos: tuple[int, int],
    line1: str,
    line2: str,
    c1: tuple[int, int, int, int],
    c2: tuple[int, int, int, int],
    subtitle: str,
    *,
    align: str = "right",
    size: int = 114,
    sub_size: int = 26,
    line_gap: int = 102,
) -> None:
    f_big = M.load_font(size, "bebas")
    f_sub = M.load_font(sub_size, "bebas")
    x, y = pos
    M.draw_tracked_text(canvas, (x, y), line1, f_big, c1, tracking=2.6, align=align, shadow_offset=5, shadow_blur=10.0, shadow_alpha=225)
    M.draw_tracked_text(canvas, (x, y + line_gap), line2, f_big, c2, tracking=2.6, align=align, shadow_offset=5, shadow_blur=10.0, shadow_alpha=225)
    M.draw_tracked_text(canvas, (x, y + line_gap * 2 + 16), subtitle, f_sub, SUB_TXT, tracking=2.2, align=align, shadow_offset=3, shadow_blur=6.0, shadow_alpha=220)


def draw_inline_bicolor_hook(
    canvas: Image.Image,
    center_x: int,
    y: int,
    part1: str,
    part2: str,
    c1: tuple[int, int, int, int],
    c2: tuple[int, int, int, int],
    subtitle: str,
    *,
    size: int = 104,
    sub_size: int = 27,
) -> None:
    f_big = M.load_font(size, "bebas")
    f_sub = M.load_font(sub_size, "bebas")
    trk = 2.6
    w1 = sum(f_big.getlength(ch) for ch in part1) + trk * max(0, len(part1) - 1)
    w2 = sum(f_big.getlength(ch) for ch in part2) + trk * max(0, len(part2) - 1)
    gap = 22
    x0 = round(center_x - (w1 + gap + w2) / 2)
    M.draw_tracked_text(canvas, (x0, y), part1, f_big, c1, tracking=trk, align="left", shadow_offset=5, shadow_blur=10.0, shadow_alpha=230)
    M.draw_tracked_text(canvas, (round(x0 + w1 + gap), y), part2, f_big, c2, tracking=trk, align="left", shadow_offset=5, shadow_blur=10.0, shadow_alpha=230)
    M.draw_tracked_text(canvas, (center_x, y + size + 8), subtitle, f_sub, SUB_TXT, tracking=2.4, align="center", shadow_offset=3, shadow_blur=6.0, shadow_alpha=225)


def make_oblique_split(panels: list[tuple[Image.Image, float, float]], slant_px: int = 85) -> Image.Image:
    """ShutterSix-style diagonal multi-panel split with crisp gold hairlines."""
    n = len(panels)
    canvas = Image.new("RGBA", (W, H), (*M.OBSIDIAN, 255))
    step = W / n
    for i, (im, ax, ay) in enumerate(panels):
        # Crop each panel wide enough to cover the slanted trapezoid cleanly
        pw = int(step + abs(slant_px) * 2 + 40)
        tile = M.crop_cover(im, pw, H, anchor_x=ax, anchor_y=ay).convert("RGBA")
        # Build polygon mask in full canvas coords
        mask = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(mask)
        x_left_top = 0 if i == 0 else round(i * step + slant_px / 2)
        x_left_bot = 0 if i == 0 else round(i * step - slant_px / 2)
        x_right_top = W if i == n - 1 else round((i + 1) * step + slant_px / 2)
        x_right_bot = W if i == n - 1 else round((i + 1) * step - slant_px / 2)
        d.polygon([(x_left_top, 0), (x_right_top, 0), (x_right_bot, H), (x_left_bot, H)], fill=255)

        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        paste_x = round((i + 0.5) * step - pw / 2)
        layer.paste(tile, (paste_x, 0))
        canvas = Image.composite(layer, canvas, mask)

    # Crisp gold diagonal divider lines
    lines = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lines)
    for i in range(1, n):
        xt = round(i * step + slant_px / 2)
        xb = round(i * step - slant_px / 2)
        ld.line((xt, 0, xb, H), fill=(*M.GOLD, 225), width=4)
    canvas.alpha_composite(lines)
    return canvas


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


# ==============================================================================
# 8 CANONICAL PROMO SHOTS (1600x900)
# ==============================================================================

def shot_01() -> tuple[Path, Path]:
    im = crisp(M.crop_cover(Image.open(FLASH_DIR / "nano_harsh_01_boudoir_16x9.jpg"), W, H, 0.44, 0.52))
    clean = im.copy()
    clean.alpha_composite(M.vignette_overlay((W, H), strength=80))

    hook = clean.copy()
    hook.alpha_composite(M.gradient_overlay((W, H), direction="right", color=(8, 6, 11), max_alpha=215, start=0.48, end=0.88))
    draw_two_line_hook(
        hook,
        (W - 58, 120),
        "FOR THOSE",
        "WHO KNOW.",
        WHITE,
        GOLD_TXT,
        "KIFFEUR = FRENCH FOR ENJOYER · PEDICURE & JEWELS FOR LUCIA",
        align="right",
        size=126,
        sub_size=26,
        line_gap=110,
    )
    return save_pair(clean, hook, "01_for_those_who_know.jpg")


def shot_02(bij5_flash: Path) -> tuple[Path, Path]:
    im = crisp(M.crop_cover(Image.open(bij5_flash), W, H, 0.34, 0.54))
    clean = im.copy()
    clean.alpha_composite(M.vignette_overlay((W, H), strength=85))

    hook = clean.copy()
    hook.alpha_composite(M.gradient_overlay((W, H), direction="right", color=(8, 6, 11), max_alpha=215, start=0.48, end=0.88))

    draw_two_line_hook(
        hook,
        (W - 58, 120),
        "29 CUSTOM",
        "3D JEWELS.",
        GOLD_TXT,
        WHITE,
        "23 TOE RINGS · 6 ANKLE CHAINS · SCULPTED IN BLENDER",
        align="right",
        size=126,
        sub_size=26,
        line_gap=110,
    )
    return save_pair(clean, hook, "02_custom_3d_jewels.jpg")


def shot_03() -> tuple[Path, Path]:
    p1 = crisp(Image.open(FLASH_DIR / "nano_harsh_01_boudoir_16x9.jpg"))
    p2 = crisp(Image.open(FLASH_DIR / "nano_harsh_02_captive_1x1.jpg"))
    p3 = crisp(Image.open(FLASH_DIR / "nano_harsh_03_clochettes_1x1.jpg"))
    clean = make_oblique_split([(p1, 0.34, 0.56), (p2, 0.56, 0.54), (p3, 0.54, 0.54)], slant_px=76)
    clean.alpha_composite(M.gradient_overlay((W, H), direction="bottom", color=(8, 6, 11), max_alpha=185, start=0.76, end=1.0))

    hook = clean.copy()
    hook.alpha_composite(M.gradient_overlay((W, H), direction="top", color=(8, 6, 11), max_alpha=225, start=0.58, end=0.98))
    draw_inline_bicolor_hook(
        hook,
        W // 2,
        44,
        "ONE CLICK.",
        "13 LOOKS.",
        WHITE,
        CRIMSON_TXT,
        "20 TOE POLISHES · 34 MANICURES · SAVE YOUR OWN PRESETS",
        size=112,
        sub_size=27,
    )
    f_lbl = M.load_font(26, "bebas")
    for cx, name in [(290, "BOUDOIR"), (800, "THE CAPTIVE"), (1310, "JINGLE PAYAL")]:
        M.draw_tracked_text(hook, (cx, H - 56), name, f_lbl, GOLD_TXT, tracking=3.2, align="center", shadow_offset=3, shadow_blur=6.0)
    return save_pair(clean, hook, "03_one_click_looks.jpg")


def shot_04() -> tuple[Path, Path]:
    # Captive 1:1 framed widescreen with feet right-of-center & midnight flash shadow left
    raw = Image.open(FLASH_DIR / "nano_harsh_02_captive_1x1.jpg").convert("RGB")
    # Build extended dark night concrete canvas on left so the full feet & studded cuff sit cleanly right-of-center
    sq = crisp(raw.resize((900, 900), Image.Resampling.LANCZOS))
    bg = crisp(M.crop_cover(raw, W, H, anchor_x=0.5, anchor_y=0.65)).filter(ImageFilter.GaussianBlur(radius=18))
    bg = ImageEnhance.Brightness(bg.convert("RGB")).enhance(0.28).convert("RGBA")
    clean = bg.copy()
    # Soft feather left edge of sq into midnight shadow
    mask = Image.new("L", (900, 900), 255)
    md = ImageDraw.Draw(mask)
    for x in range(180):
        a = round((x / 180.0) ** 1.5 * 255)
        md.line((x, 0, x, 900), fill=a)
    sq.putalpha(mask)
    clean.alpha_composite(sq, (W - 900, 0))
    clean.alpha_composite(M.gradient_overlay((W, H), direction="left", color=(7, 5, 10), max_alpha=235, start=0.45, end=0.72))

    hook = clean.copy()
    draw_two_line_hook(
        hook,
        (66, 155),
        "SAY IT.",
        "YOU LOOKED.",
        CRIMSON_TXT,
        WHITE,
        "ZERO JUDGMENT · ZERO SAVE POLLUTION · ALWAYS REVERSIBLE",
        align="left",
        size=126,
        sub_size=26,
        line_gap=110,
    )
    return save_pair(clean, hook, "04_say_it_you_looked.jpg")


def shot_05() -> tuple[Path, Path]:
    left = crisp(Image.open(FLASH_DIR / "nano_harsh_04_reine_16x9.jpg"))
    right = crisp(Image.open(FLASH_DIR / "nano_harsh_03_clochettes_1x1.jpg"))
    clean = make_oblique_split([(left, 0.36, 0.56), (right, 0.54, 0.52)], slant_px=96)
    clean.alpha_composite(M.gradient_overlay((W, H), direction="bottom", color=(8, 6, 11), max_alpha=175, start=0.78, end=1.0))

    hook = clean.copy()
    hook.alpha_composite(M.gradient_overlay((W, H), direction="top", color=(8, 6, 11), max_alpha=225, start=0.58, end=0.98))
    draw_inline_bicolor_hook(
        hook,
        W // 2,
        44,
        "TWENTY-TWO BELLS.",
        "NO SECRETS.",
        WHITE,
        GOLD_TXT,
        "RINGS SLIP SHOES OFF · ANKLETS KEEP HEELS · STORY MONITOR UNTOUCHED",
        size=104,
        sub_size=26,
    )
    f_lbl = M.load_font(26, "bebas")
    M.draw_tracked_text(hook, (420, H - 56), "ICE QUEEN · TRIO RINGS", f_lbl, WHITE, tracking=3.0, align="center", shadow_offset=3, shadow_blur=6.0)
    M.draw_tracked_text(hook, (1200, H - 56), "JINGLE · 22-BELL PAYAL", f_lbl, GOLD_TXT, tracking=3.0, align="center", shadow_offset=3, shadow_blur=6.0)
    return save_pair(clean, hook, "05_bells_and_gold.jpg")


def shot_06() -> tuple[Path, Path]:
    # Composite Claude's brand-new English F11 drawer (right 410px of docs/assets/tiroir-en.jpg)
    # seamlessly over our Harsh-Flash Boudoir background (left)!
    tiroir_full = Image.open(DOCS_ASSETS / "tiroir-en.jpg").convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    drawer_x = 1208  # exact start of the crisp dark F11 drawer panel in 1600x900
    drawer_panel = tiroir_full.crop((drawer_x, 0, W, H)).convert("RGBA")

    # Left gameplay view: Harsh-Flash Boudoir framed so Lucia's feet sit cleanly left of the drawer
    bg = crisp(M.crop_cover(Image.open(FLASH_DIR / "nano_harsh_01_boudoir_16x9.jpg"), W, H, 0.36, 0.50))
    clean = bg.copy()
    # Soft drop shadow cast by the drawer onto the game view
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((drawer_x - 24, 0, drawer_x, H), fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=14))
    clean.alpha_composite(sh)
    clean.alpha_composite(drawer_panel, (drawer_x, 0))

    hook = clean.copy()
    hook.alpha_composite(M.gradient_overlay((W, H), direction="top", color=(8, 6, 11), max_alpha=210, start=0.56, end=0.98))
    # Re-paste crisp drawer on top so the top gradient never dims the UI header!
    hook.alpha_composite(drawer_panel, (drawer_x, 0))
    draw_two_line_hook(
        hook,
        (58, 52),
        "PRESS F11.",
        "DON'T BLINK.",
        GOLD_TXT,
        WHITE,
        "7 TABS IN-GAME · 8 BOUDOIR ANGLES · X2 ZOOM & SOFT LAMP",
        align="left",
        size=110,
        sub_size=25,
        line_gap=96,
    )
    return save_pair(clean, hook, "06_in_game_drawer.jpg")


def shot_07() -> tuple[Path, Path]:
    # Moody blurred Harsh-Flash Boudoir backdrop + Claude's brand-new app-en.jpg (12:43) in a floating hero frame
    bg = Image.open(FLASH_DIR / "nano_harsh_01_boudoir_16x9.jpg").convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(radius=22))
    bg = ImageEnhance.Brightness(bg).enhance(0.28).convert("RGBA")
    bg.alpha_composite(M.radial_glow((W, H), (1050, 470), 540, M.CRIMSON, 65))
    bg.alpha_composite(M.radial_glow((W, H), (400, 260), 380, M.GOLD, 42))

    app_im = Image.open(DOCS_ASSETS / "app-en.jpg").convert("RGBA")
    app_w = 1040
    app_h = round(app_im.height * (app_w / app_im.width))  # 650px
    app_im = app_im.resize((app_w, app_h), Image.Resampling.LANCZOS)

    # Clean version: centered floating companion window
    clean = bg.copy()
    cx0, cy0 = (W - app_w) // 2, (H - app_h) // 2
    M.paste_framed_card(clean, app_im, (cx0, cy0, cx0 + app_w, cy0 + app_h), radius=18, border_color=(*M.GOLD, 210), border_w=3)

    # Hook version: app slightly right/down, bold editorial headline top-left
    hook = bg.copy()
    aw2 = 960
    ah2 = round(app_im.height * (aw2 / app_im.width))  # 600px
    ax0, ay0 = W - aw2 - 52, (H - ah2) // 2 + 28
    M.paste_framed_card(hook, app_im, (ax0, ay0, ax0 + aw2, ay0 + ah2), radius=18, border_color=(*M.GOLD, 225), border_w=3)

    draw_two_line_hook(
        hook,
        (58, 170),
        "SECOND",
        "SCREEN.",
        WHITE,
        CRIMSON_TXT,
        "TAURI DESKTOP APP · LIVE SYNC",
        align="left",
        size=118,
        sub_size=26,
        line_gap=104,
    )
    f_sub2 = M.load_font(26, "bebas")
    M.draw_tracked_text(hook, (58, 434), "SHUTTERSIX 4K DLSS 5 OR STANDALONE", f_sub2, GOLD_TXT, tracking=2.2, align="left", shadow_offset=3, shadow_blur=6.0)
    return save_pair(clean, hook, "07_second_screen_app.jpg")


def shot_08() -> tuple[Path, Path]:
    # Left 52%: real in-game Red Stiletto hand capture graded with Harsh Flash; Right 48%: crisp 3x3 mosaic of real manicures from p4.jpg!
    hand_raw = Image.open(CAP / "hand_xfb12b332.jpg").convert("RGB")
    hand_flash = apply_optical_harsh_flash(hand_raw, center=(0.56, 0.62), gain=1.65, radius=0.56, floor=0.18, seed=88)

    p4 = Image.open(CAP / "p4.jpg").convert("RGB")
    # p4 is a 7 cols x 5 rows sheet of 35 real manicure close-ups! Pick 9 bold varied manicures (3x3 crisp grid)
    picks = [
        (3, 0), (4, 0), (5, 0),   # carmin, stiletto, felin
        (0, 1), (3, 1), (5, 1),   # panthere, gothique, dentelle
        (4, 2), (3, 3), (1, 4),   # chrome, python, flammes
    ]
    cw4, ch4 = p4.width // 7, p4.height // 5
    clean = Image.new("RGBA", (W, H), (*M.OBSIDIAN, 255))

    split_x = 840
    left_im = M.crop_cover(hand_flash, split_x, H, anchor_x=0.52, anchor_y=0.54)
    clean.alpha_composite(left_im, (0, 0))

    # Right 3x3 mosaic of Claude's real manicures
    gx0 = split_x + 14
    gy0 = 14
    gap = 10
    tw = (W - gx0 - 14 - 2 * gap) // 3
    th = (H - 28 - 2 * gap) // 3
    for idx, (col, row) in enumerate(picks):
        tile = p4.crop((col * cw4 + 4, row * ch4 + 28, (col + 1) * cw4 - 4, (row + 1) * ch4 - 4))
        tile_g = crisp(tile, contrast=1.12, color=1.16, sharp=75)
        r, c = divmod(idx, 3)
        x0 = gx0 + c * (tw + gap)
        y0 = gy0 + r * (th + gap)
        M.paste_framed_card(clean, tile_g, (x0, y0, x0 + tw, y0 + th), radius=10, border_color=(*M.GOLD, 185), border_w=2)

    # Gold divider
    div = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(div).rectangle((split_x - 2, 0, split_x + 2, H), fill=(*M.GOLD, 225))
    clean.alpha_composite(div)

    hook = clean.copy()
    hook.alpha_composite(M.gradient_overlay((split_x, H), direction="top", color=(8, 6, 11), max_alpha=225, start=0.52, end=0.96), (0, 0))
    draw_two_line_hook(
        hook,
        (54, 46),
        "MATCH THE HANDS.",
        "OBVIOUSLY.",
        GOLD_TXT,
        WHITE,
        "34 MANICURES · STILETTO RED, BLACK CHROME, LACE & MORE",
        align="left",
        size=104,
        sub_size=25,
        line_gap=92,
    )
    return save_pair(clean, hook, "08_match_the_hands.jpg")


def shot_09() -> tuple[Path, Path]:
    """All 29 original Blender 3D jewels studio sheet in crisp 16:9 (zero text overlap)."""
    bg = Image.new("RGBA", (W, H), (22, 24, 29, 255))
    bg.alpha_composite(M.radial_glow((W, H), (1080, 450), 620, M.GOLD, 36))
    bg.alpha_composite(M.radial_glow((W, H), (360, 260), 460, M.CRIMSON, 42))

    sheet_src = Image.open(ROOT / "docs" / "bijoux_blender.png").convert("RGBA")

    # Clean version: full uncropped 29-jewel sheet centered on dark obsidian backdrop
    clean = bg.copy()
    ch = H - 64
    cw = round(sheet_src.width * (ch / sheet_src.height))
    sh_clean = sheet_src.resize((cw, ch), Image.Resampling.LANCZOS)
    cx0, cy0 = (W - cw) // 2, (H - ch) // 2
    M.paste_framed_card(clean, sh_clean, (cx0, cy0, cx0 + cw, cy0 + ch), radius=14, border_color=(*M.GOLD, 185), border_w=2)

    # Hook version: sheet framed right, editorial headline left (zero overlap with labels)
    hook = bg.copy()
    hh = H - 72
    hw = round(sheet_src.width * (hh / sheet_src.height))  # ~965px wide for 828px tall
    sh_hook = sheet_src.resize((hw, hh), Image.Resampling.LANCZOS)
    hx0, hy0 = W - hw - 44, (H - hh) // 2
    M.paste_framed_card(hook, sh_hook, (hx0, hy0, hx0 + hw, hy0 + hh), radius=14, border_color=(*M.GOLD, 210), border_w=2)

    draw_two_line_hook(
        hook,
        (56, 155),
        "ALL 29",
        "MODELS.",
        GOLD_TXT,
        WHITE,
        "23 TOE RINGS · 6 ANKLE CHAINS",
        align="left",
        size=122,
        sub_size=26,
        line_gap=108,
    )
    f_sub2 = M.load_font(26, "bebas")
    M.draw_tracked_text(hook, (56, 425), "REAL .ZDR MESHES · SCULPTED IN BLENDER", f_sub2, CRIMSON_TXT, tracking=2.2, align="left", shadow_offset=3, shadow_blur=6.0)
    M.draw_tracked_text(hook, (56, 466), "PINNED TO TOE10 · TOE20 · CALF BONES", f_sub2, SUB_TXT, tracking=2.2, align="left", shadow_offset=3, shadow_blur=6.0)
    return save_pair(clean, hook, "09_29_jewels_sheet.jpg")


def shot_10() -> tuple[Path, Path]:
    """Guided Windows Installer (Kiffeurs-Setup-v1.0.0.exe) + save safety reassurance (ShutterSix style)."""
    bg = Image.open(FLASH_DIR / "nano_harsh_01_boudoir_16x9.jpg").convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(radius=24))
    bg = ImageEnhance.Brightness(bg).enhance(0.24).convert("RGBA")
    bg.alpha_composite(M.radial_glow((W, H), (1080, 460), 540, M.GOLD, 48))
    bg.alpha_composite(M.radial_glow((W, H), (360, 280), 420, M.CRIMSON, 56))

    inst = Image.open(ROOT / "guide" / "photos" / "assistant.en.png").convert("RGBA")

    # Clean version: centered installer window
    clean = bg.copy()
    cw = 840
    ch = round(inst.height * (cw / inst.width))
    inst_c = inst.resize((cw, ch), Image.Resampling.LANCZOS)
    cx0, cy0 = (W - cw) // 2, (H - ch) // 2
    M.paste_framed_card(clean, inst_c, (cx0, cy0, cx0 + cw, cy0 + ch), radius=14, border_color=(*M.GOLD, 210), border_w=3)

    # Hook version: installer right, clear trust copy left
    hook = bg.copy()
    hw = 820
    hh = round(inst.height * (hw / inst.width))
    inst_h = inst.resize((hw, hh), Image.Resampling.LANCZOS)
    hx0, hy0 = W - hw - 52, (H - hh) // 2 + 12
    M.paste_framed_card(hook, inst_h, (hx0, hy0, hx0 + hw, hy0 + hh), radius=14, border_color=(*M.GOLD, 225), border_w=3)

    draw_two_line_hook(
        hook,
        (58, 155),
        "ONE-CLICK",
        "SETUP.",
        WHITE,
        GOLD_TXT,
        "GUIDED INSTALLER · AUTO-DETECTS VISE",
        align="left",
        size=122,
        sub_size=26,
        line_gap=108,
    )
    f_sub2 = M.load_font(26, "bebas")
    M.draw_tracked_text(hook, (58, 425), "ZERO SAVE POLLUTION · CLEAN UNINSTALL", f_sub2, CRIMSON_TXT, tracking=2.2, align="left", shadow_offset=3, shadow_blur=6.0)
    M.draw_tracked_text(hook, (58, 466), "OFFLINE EN / FR GUIDE · NO RESHADE NEEDED", f_sub2, SUB_TXT, tracking=2.2, align="left", shadow_offset=3, shadow_blur=6.0)
    return save_pair(clean, hook, "10_guided_installer.jpg")


def build_planche(hook_paths: list[Path]) -> Path:
    # 5 cols x 2 rows at 640x360 each -> 3200x720 crisp contact sheet (like ShutterSix/promo/planche.jpg)
    cols, rows = 5, 2
    cw, ch = 640, 360
    sheet = Image.new("RGB", (cols * cw, rows * ch), (12, 10, 15))
    for i, p in enumerate(hook_paths):
        im = Image.open(p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
        sheet.paste(im, ((i % cols) * cw, (i // cols) * ch))
    out = ROOT / "promo" / "planche.jpg"
    sheet.save(out, quality=91, subsampling=0, optimize=True)
    print(f"[ok] Planche -> {out} ({out.stat().st_size/1024:.1f} KB)")
    return out


def main() -> None:
    bij5_flash = stage_bij5_flash()
    pairs = [
        shot_01(),
        shot_02(bij5_flash),
        shot_03(),
        shot_04(),
        shot_05(),
        shot_06(),
        shot_07(),
        shot_08(),
        shot_09(),
        shot_10(),
    ]
    build_planche([h for _, h in pairs])


if __name__ == "__main__":
    main()
