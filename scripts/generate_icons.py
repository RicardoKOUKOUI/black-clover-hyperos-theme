#!/usr/bin/env python3
"""
Generate crisp 192x192 Black Clover Dark & Crimson (KRX_404) icons for HyperOS .mtz.
Uses 4x supersampling (768x768 -> 192x192 LANCZOS) for ultra-clean vector-like edges.
Also generates icon_mask.png, icon_border.png, icon_pattern.png, icon_bg.png, and transform_config.xml
so unmapped third-party apps automatically get the dark obsidian + crimson trim.
"""

import math
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

S = 4  # 4x supersampling
SIZE = 192
CANVAS = SIZE * S  # 768

BG_DARK = (12, 12, 15, 255)
BG_INNER = (18, 18, 22, 255)
CRIMSON = (217, 26, 42, 255)       # #D91A2A
CRIMSON_GLOW = (217, 26, 42, 110)
CRIMSON_SOFT = (180, 20, 36, 175)
WHITE = (242, 242, 245, 255)
MUTED = (185, 185, 195, 255)


def make_base_tile() -> Image.Image:
    """Create matte obsidian squircle with subtle glowing crimson anti-magic border."""
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    pad = 36
    radius = 168

    # Subtle crimson outer glow
    glow = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([pad, pad, CANVAS - pad, CANVAS - pad], radius=radius, outline=CRIMSON_GLOW, width=28)
    glow = glow.filter(ImageFilter.GaussianBlur(radius=18))
    img = Image.alpha_composite(img, glow)

    # Matte obsidian body
    body = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    bd.rounded_rectangle([pad, pad, CANVAS - pad, CANVAS - pad], radius=radius, fill=BG_DARK)
    # Subtle inner darker gradient card
    bd.rounded_rectangle([pad + 18, pad + 18, CANVAS - pad - 18, CANVAS - pad - 18], radius=radius - 14, fill=BG_INNER)
    # Crisp crimson anti-magic trim
    bd.rounded_rectangle([pad + 6, pad + 6, CANVAS - pad - 6, CANVAS - pad - 6], radius=radius - 4, outline=CRIMSON, width=10)
    img = Image.alpha_composite(img, body)
    return img


def finish(img: Image.Image) -> Image.Image:
    return img.resize((SIZE, SIZE), Image.Resampling.LANCZOS)


def draw_phone(d: ImageDraw.ImageDraw):
    # Minimalist handset
    d.arc([230, 230, 538, 538], 130, 320, fill=WHITE, width=38)
    d.rounded_rectangle([240, 230, 330, 330], radius=24, fill=CRIMSON)
    d.rounded_rectangle([438, 438, 538, 528], radius=24, fill=WHITE)


def draw_contacts(d: ImageDraw.ImageDraw):
    d.ellipse([316, 210, 452, 346], fill=WHITE)
    d.pieslice([216, 370, 552, 660], 180, 360, fill=CRIMSON)


def draw_messages(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([200, 230, 568, 470], radius=64, outline=WHITE, width=28)
    d.polygon([(270, 462), (245, 555), (355, 466)], fill=WHITE)
    for x in (300, 384, 468):
        d.ellipse([x - 20, 330, x + 20, 370], fill=CRIMSON)


def draw_settings(d: ImageDraw.ImageDraw):
    cx, cy = 384, 384
    for i in range(8):
        ang = math.radians(i * 45)
        x1 = cx + math.cos(ang) * 145
        y1 = cy + math.sin(ang) * 145
        x2 = cx + math.cos(ang) * 195
        y2 = cy + math.sin(ang) * 195
        d.line([(x1, y1), (x2, y2)], fill=WHITE, width=44)
    d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], outline=WHITE, width=42)
    d.ellipse([cx - 64, cy - 64, cx + 64, cy + 64], outline=CRIMSON, width=26)


def draw_camera(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([200, 265, 568, 520], radius=48, outline=WHITE, width=26)
    d.rounded_rectangle([305, 215, 463, 275], radius=22, fill=WHITE)
    d.ellipse([306, 314, 462, 470], outline=CRIMSON, width=28)
    d.ellipse([354, 362, 414, 422], fill=WHITE)


def draw_gallery(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([200, 225, 568, 543], radius=40, outline=WHITE, width=24)
    d.polygon([(225, 518), (335, 360), (425, 470), (485, 395), (545, 518)], fill=WHITE)
    d.ellipse([440, 270, 512, 342], fill=CRIMSON)


def draw_clock(d: ImageDraw.ImageDraw):
    d.ellipse([206, 206, 562, 562], outline=WHITE, width=26)
    d.line([(384, 384), (384, 265)], fill=WHITE, width=24)
    d.line([(384, 384), (475, 425)], fill=CRIMSON, width=24)
    d.ellipse([364, 364, 404, 404], fill=CRIMSON)


def draw_calculator(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([235, 195, 533, 573], radius=36, outline=WHITE, width=24)
    d.rounded_rectangle([275, 235, 493, 315], radius=16, fill=CRIMSON)
    for r in range(3):
        for c in range(3):
            x = 280 + c * 74
            y = 355 + r * 68
            col = CRIMSON if (r == 2 and c == 2) else WHITE
            d.rounded_rectangle([x, y, x + 50, y + 46], radius=10, fill=col)


def draw_calendar(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([208, 235, 560, 555], radius=38, outline=WHITE, width=24)
    d.line([(208, 325), (560, 325)], fill=CRIMSON, width=24)
    d.rounded_rectangle([285, 195, 315, 270], radius=10, fill=CRIMSON)
    d.rounded_rectangle([453, 195, 483, 270], radius=10, fill=CRIMSON)
    for r in range(2):
        for c in range(3):
            x = 278 + c * 82
            y = 378 + r * 72
            d.rounded_rectangle([x, y, x + 46, y + 42], radius=8, fill=WHITE if not (r == 0 and c == 1) else CRIMSON)


def draw_files(d: ImageDraw.ImageDraw):
    d.polygon([(200, 250), (345, 250), (385, 300), (568, 300), (568, 530), (200, 530)], outline=WHITE, width=26)
    d.line([(200, 345), (568, 345)], fill=CRIMSON, width=22)


def draw_notes(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([235, 200, 533, 568], radius=34, outline=WHITE, width=24)
    for i, y in enumerate((280, 355, 430, 500)):
        w = 210 if i < 3 else 130
        d.line([(280, y), (280 + w, y)], fill=CRIMSON if i == 0 else WHITE, width=22)


def draw_security(d: ImageDraw.ImageDraw):
    d.polygon([(384, 195), (545, 255), (520, 445), (384, 575), (248, 445), (223, 255)], outline=WHITE, width=26)
    d.line([(320, 390), (368, 440), (460, 325)], fill=CRIMSON, width=28)


def draw_themes(d: ImageDraw.ImageDraw):
    # Five-leaf clover inspired emblem
    cx, cy = 384, 384
    for i in range(5):
        ang = math.radians(-90 + i * 72)
        px = cx + math.cos(ang) * 95
        py = cy + math.sin(ang) * 95
        col = CRIMSON if i == 0 else WHITE
        d.ellipse([px - 58, py - 58, px + 58, py + 58], outline=col, width=22)
    d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], fill=CRIMSON)


def draw_browser(d: ImageDraw.ImageDraw):
    d.ellipse([206, 206, 562, 562], outline=WHITE, width=24)
    d.ellipse([300, 206, 468, 562], outline=WHITE, width=20)
    d.line([(206, 384), (562, 384)], fill=CRIMSON, width=22)
    d.line([(235, 295), (533, 295)], fill=WHITE, width=16)
    d.line([(235, 473), (533, 473)], fill=WHITE, width=16)


def draw_playstore(d: ImageDraw.ImageDraw):
    d.polygon([(255, 215), (545, 384), (255, 553)], outline=WHITE, width=26)
    d.line([(265, 225), (435, 445)], fill=CRIMSON, width=20)
    d.line([(265, 543), (435, 323)], fill=CRIMSON, width=20)


def draw_whatsapp(d: ImageDraw.ImageDraw):
    d.arc([210, 210, 558, 558], 25, 345, fill=WHITE, width=26)
    d.polygon([(235, 495), (205, 568), (295, 540)], fill=WHITE)
    d.arc([295, 295, 473, 473], 130, 310, fill=CRIMSON, width=30)


def draw_instagram(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([215, 215, 553, 553], radius=92, outline=WHITE, width=26)
    d.ellipse([300, 300, 468, 468], outline=CRIMSON, width=26)
    d.ellipse([468, 260, 504, 296], fill=WHITE)


def draw_youtube(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([195, 255, 573, 513], radius=70, outline=WHITE, width=26)
    d.polygon([(345, 325), (465, 384), (345, 443)], fill=CRIMSON)


def draw_spotify(d: ImageDraw.ImageDraw):
    d.ellipse([206, 206, 562, 562], outline=WHITE, width=24)
    for dy, rad, col in [(-35, 115, CRIMSON), (25, 95, WHITE), (80, 75, WHITE)]:
        d.arc([384 - rad, 384 + dy - rad // 2, 384 + rad, 384 + dy + rad], 210, 330, fill=col, width=24)


def draw_github(d: ImageDraw.ImageDraw):
    # Clean stylized code/octocat mark
    d.ellipse([220, 220, 548, 548], outline=WHITE, width=24)
    d.line([(330, 320), (270, 384), (330, 448)], fill=WHITE, width=26)
    d.line([(438, 320), (498, 384), (438, 448)], fill=WHITE, width=26)
    d.line([(406, 305), (362, 463)], fill=CRIMSON, width=24)


def draw_terminal(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([200, 230, 568, 538], radius=40, outline=WHITE, width=24)
    d.line([(265, 325), (345, 384), (265, 443)], fill=WHITE, width=28)
    d.line([(375, 443), (495, 443)], fill=CRIMSON, width=28)


def draw_telegram(d: ImageDraw.ImageDraw):
    d.polygon([(200, 380), (560, 230), (495, 545), (365, 445)], outline=WHITE, width=24)
    d.line([(365, 445), (545, 245)], fill=CRIMSON, width=20)


def draw_tiktok(d: ImageDraw.ImageDraw):
    d.arc([255, 395, 415, 555], 0, 300, fill=WHITE, width=30)
    d.line([(400, 475), (400, 215)], fill=WHITE, width=30)
    d.arc([400, 200, 545, 330], 90, 180, fill=CRIMSON, width=30)


def draw_gmail(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([200, 250, 568, 518], radius=34, outline=WHITE, width=24)
    d.line([(215, 268), (384, 405), (553, 268)], fill=CRIMSON, width=26)


def draw_maps(d: ImageDraw.ImageDraw):
    d.ellipse([268, 205, 500, 437], outline=WHITE, width=26)
    d.polygon([(285, 378), (384, 565), (483, 378)], fill=CRIMSON)
    d.ellipse([338, 275, 430, 367], fill=BG_INNER)


def draw_music(d: ImageDraw.ImageDraw):
    d.line([(320, 480), (320, 245), (505, 210), (505, 445)], fill=WHITE, width=26)
    d.ellipse([240, 440, 340, 530], fill=CRIMSON)
    d.ellipse([425, 405, 525, 495], fill=CRIMSON)


def draw_weather(d: ImageDraw.ImageDraw):
    d.ellipse([395, 215, 525, 345], fill=CRIMSON)
    d.rounded_rectangle([215, 355, 545, 505], radius=75, fill=WHITE)
    d.ellipse([255, 285, 415, 445], fill=WHITE)


def draw_recorder(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([328, 210, 440, 420], radius=56, outline=WHITE, width=24)
    d.arc([265, 290, 503, 485], 0, 180, fill=CRIMSON, width=24)
    d.line([(384, 485), (384, 555)], fill=WHITE, width=24)
    d.line([(315, 555), (453, 555)], fill=WHITE, width=24)


def draw_compass(d: ImageDraw.ImageDraw):
    d.ellipse([206, 206, 562, 562], outline=WHITE, width=24)
    d.polygon([(384, 250), (435, 384), (384, 365), (333, 384)], fill=CRIMSON)
    d.polygon([(384, 518), (435, 384), (384, 403), (333, 384)], fill=WHITE)


def draw_radio(d: ImageDraw.ImageDraw):
    d.rounded_rectangle([205, 290, 563, 525], radius=38, outline=WHITE, width=24)
    d.line([(265, 290), (475, 205)], fill=CRIMSON, width=22)
    d.ellipse([255, 360, 365, 470], outline=CRIMSON, width=22)
    d.line([(415, 375), (515, 375)], fill=WHITE, width=20)
    d.line([(415, 435), (515, 435)], fill=WHITE, width=20)


ICON_MAP = {
    # Phone & Contacts
    "com.android.contacts.png": draw_contacts,
    "com.android.contacts.activities.TwelveKeyDialer.png": draw_phone,
    "com.google.android.dialer.png": draw_phone,
    "com.google.android.contacts.png": draw_contacts,
    # Messages
    "com.android.mms.png": draw_messages,
    "com.google.android.apps.messaging.png": draw_messages,
    # Core Xiaomi / Android system
    "com.android.settings.png": draw_settings,
    "com.android.camera.png": draw_camera,
    "com.miui.gallery.png": draw_gallery,
    "com.android.deskclock.png": draw_clock,
    "com.miui.calculator.png": draw_calculator,
    "com.android.calendar.png": draw_calendar,
    "com.xiaomi.calendar.png": draw_calendar,
    "com.android.fileexplorer.png": draw_files,
    "com.mi.android.globalFileexplorer.png": draw_files,
    "com.miui.notes.png": draw_notes,
    "com.miui.securitycenter.png": draw_security,
    "com.android.thememanager.png": draw_themes,
    "com.miui.weather2.png": draw_weather,
    "com.android.soundrecorder.png": draw_recorder,
    "com.miui.compass.png": draw_compass,
    "com.miui.fm.png": draw_radio,
    "com.miui.player.png": draw_music,
    "com.mi.globalbrowser.png": draw_browser,
    # Popular third-party apps
    "com.android.chrome.png": draw_browser,
    "com.android.vending.png": draw_playstore,
    "com.whatsapp.png": draw_whatsapp,
    "com.instagram.android.png": draw_instagram,
    "com.google.android.youtube.png": draw_youtube,
    "com.spotify.music.png": draw_spotify,
    "com.github.android.png": draw_github,
    "com.termux.png": draw_terminal,
    "org.telegram.messenger.png": draw_telegram,
    "com.zhiliaoapp.musically.png": draw_tiktok,
    "com.google.android.gm.png": draw_gmail,
    "com.google.android.apps.maps.png": draw_maps,
}


def generate_mask_assets(out_dir: Path):
    """Generate icon_mask, icon_border, icon_pattern, icon_bg for automatic framing of unmapped apps."""
    pad = 36
    radius = 168

    # icon_mask.png: white rounded square where app icon is visible
    mask = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([pad + 20, pad + 20, CANVAS - pad - 20, CANVAS - pad - 20], radius=radius - 16, fill=(255, 255, 255, 255))
    finish(mask).save(out_dir / "icon_mask.png", optimize=True)

    # icon_bg.png: obsidian dark backing behind unmapped app icons
    bg = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bg)
    bd.rounded_rectangle([pad, pad, CANVAS - pad, CANVAS - pad], radius=radius, fill=BG_DARK)
    finish(bg).save(out_dir / "icon_bg.png", optimize=True)

    # icon_border.png: crimson anti-magic glowing frame overlaid on unmapped icons
    border = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    glow = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([pad + 6, pad + 6, CANVAS - pad - 6, CANVAS - pad - 6], radius=radius - 4, outline=CRIMSON_GLOW, width=26)
    glow = glow.filter(ImageFilter.GaussianBlur(radius=14))
    border = Image.alpha_composite(border, glow)
    bd2 = ImageDraw.Draw(border)
    bd2.rounded_rectangle([pad + 6, pad + 6, CANVAS - pad - 6, CANVAS - pad - 6], radius=radius - 4, outline=CRIMSON, width=10)
    finish(border).save(out_dir / "icon_border.png", optimize=True)

    # icon_pattern.png: subtle dark smoky tint over unmapped icons so bright third-party icons look darker
    pat = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pat)
    pd.rounded_rectangle([pad + 18, pad + 18, CANVAS - pad - 18, CANVAS - pad - 18], radius=radius - 14, fill=(10, 8, 12, 72))
    finish(pat).save(out_dir / "icon_pattern.png", optimize=True)


def generate_contact_sheet(out_dir: Path, sheet_path: Path):
    """Build a crisp 6x5 preview sheet of generated icons for visual QA."""
    names = [
        ("Phone", "com.google.android.dialer.png"),
        ("Messages", "com.android.mms.png"),
        ("Chrome", "com.android.chrome.png"),
        ("Camera", "com.android.camera.png"),
        ("Settings", "com.android.settings.png"),
        ("WhatsApp", "com.whatsapp.png"),
        ("YouTube", "com.google.android.youtube.png"),
        ("Spotify", "com.spotify.music.png"),
        ("GitHub", "com.github.android.png"),
        ("Termux", "com.termux.png"),
        ("Gallery", "com.miui.gallery.png"),
        ("Files", "com.android.fileexplorer.png"),
        ("Clock", "com.android.deskclock.png"),
        ("Calendar", "com.android.calendar.png"),
        ("Notes", "com.miui.notes.png"),
        ("Security", "com.miui.securitycenter.png"),
        ("Themes", "com.android.thememanager.png"),
        ("Instagram", "com.instagram.android.png"),
        ("Telegram", "org.telegram.messenger.png"),
        ("TikTok", "com.zhiliaoapp.musically.png"),
        ("Gmail", "com.google.android.gm.png"),
        ("Maps", "com.google.android.apps.maps.png"),
        ("Music", "com.miui.player.png"),
        ("Play Store", "com.android.vending.png"),
    ]
    cols, rows = 6, 4
    cell = 220
    margin = 40
    sheet = Image.new("RGB", (cols * cell + margin * 2, rows * cell + margin * 2), (10, 10, 13))
    for idx, (_, fn) in enumerate(names):
        r, c = divmod(idx, cols)
        ic = Image.open(out_dir / fn).convert("RGBA")
        x = margin + c * cell + (cell - SIZE) // 2
        y = margin + r * cell + (cell - SIZE) // 2
        sheet.paste(ic, (x, y), ic)
    sheet.save(sheet_path, quality=92, optimize=True)


def generate_all(out_dir: Path, sheet_path: Path | None = None):
    out_dir.mkdir(parents=True, exist_ok=True)
    for filename, fn in ICON_MAP.items():
        tile = make_base_tile()
        draw = ImageDraw.Draw(tile)
        fn(draw)
        finish(tile).save(out_dir / filename, optimize=True)
    generate_mask_assets(out_dir)
    if sheet_path is not None:
        generate_contact_sheet(out_dir, sheet_path)
    print(f"Generated {len(ICON_MAP)} icons + 4 mask assets in {out_dir}")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    out = root / "src" / "icons" / "res" / "drawable-xxhdpi"
    sheet = root / "previews" / "preview_icons_0.jpg"
    generate_all(out, sheet)
