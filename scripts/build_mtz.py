#!/usr/bin/env python3
"""
Build the lightweight Black Clover Dark (KRX_404) HyperOS .mtz theme package.
- Optimizes wallpapers to crisp, fast-loading 1080x1920 progressive JPEGs.
- Generates 36 matte-obsidian + crimson-border 192x192 icons + universal mask/border assets.
- Builds darkened low-opacity Captain Yami Sukehiro system app backgrounds.
- Packages valid MIUI/HyperOS module ZIPs (no .zip extension) into the final .mtz archive.
- Verifies ZIP integrity for both the outer .mtz and every inner module.
"""

import io
import os
import shutil
import sys
import zipfile
from pathlib import Path
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import generate_icons  # noqa: E402


def optimize_wallpaper(src: Path, dst: Path, size=(1080, 1920), quality=86):
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGB")
    im = im.resize(size, Image.Resampling.LANCZOS)
    im.save(dst, format="JPEG", quality=quality, optimize=True, progressive=True)


def make_subtle_system_bg(src: Path, dst: Path, size=(1080, 1920)):
    """Create a very dark, low-opacity Yami Sukehiro background so system app text stays 100% crisp."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGB").resize(size, Image.Resampling.LANCZOS)
    # Darken & slightly desaturate so it acts as a classy subtle watermark behind UI lists
    im = ImageEnhance.Brightness(im).enhance(0.32)
    im = ImageEnhance.Contrast(im).enhance(0.88)
    base = Image.new("RGB", size, (10, 10, 13))
    blended = Image.blend(base, im, alpha=0.65)
    blended.save(dst, format="JPEG", quality=82, optimize=True, progressive=True)


def zip_dir_to_bytes(folder: Path) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                zf.write(path, path.relative_to(folder).as_posix())
    data = buf.getvalue()
    # Verify inner module zip integrity
    with zipfile.ZipFile(io.BytesIO(data), "r") as check:
        bad = check.testzip()
        if bad is not None:
            raise RuntimeError(f"Corrupt entry in module {folder.name}: {bad}")
    return data


def build():
    # 1. Generate icons & icon preview sheet
    icons_drawable = ROOT / "src" / "icons" / "res" / "drawable-xxhdpi"
    generate_icons.generate_all(icons_drawable, ROOT / "previews" / "preview_icons_0.jpg")

    # 2. Optimize final wallpapers (from raw generated artwork if present)
    raw_lock = ROOT / "assets" / "wallpapers" / "lock_wallpaper_raw.jpg"
    raw_home = ROOT / "assets" / "wallpapers" / "home_wallpaper_raw.jpg"
    raw_yami = ROOT / "assets" / "wallpapers" / "yami_wallpaper_raw.jpg"

    final_lock = ROOT / "assets" / "wallpapers" / "default_lock_wallpaper.jpg"
    final_home = ROOT / "assets" / "wallpapers" / "default_wallpaper.jpg"
    final_yami_wa = ROOT / "assets" / "whatsapp" / "yami_sukehiro_whatsapp_dark.jpg"

    if raw_lock.exists():
        optimize_wallpaper(raw_lock, final_lock, size=(1080, 1920), quality=86)
    if raw_home.exists():
        optimize_wallpaper(raw_home, final_home, size=(1080, 1920), quality=86)
    if raw_yami.exists():
        optimize_wallpaper(raw_yami, final_yami_wa, size=(1080, 1920), quality=86)

    # 3. Create subtle Yami Sukehiro system app backgrounds for Contacts/Dialer & Messages
    yami_src = raw_yami if raw_yami.exists() else final_yami_wa
    contacts_bg_dir = ROOT / "src" / "com.android.contacts" / "res" / "drawable-xxhdpi"
    mms_bg_dir = ROOT / "src" / "com.android.mms" / "res" / "drawable-xxhdpi"
    subtle_bg = contacts_bg_dir / "dialer_background.jpg"
    make_subtle_system_bg(yami_src, subtle_bg, size=(1080, 1920))
    shutil.copy2(subtle_bg, contacts_bg_dir / "contact_list_background.jpg")
    shutil.copy2(subtle_bg, contacts_bg_dir / "dial_background_texture.jpg")
    mms_bg_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(subtle_bg, mms_bg_dir / "conversation_bg.jpg")
    shutil.copy2(subtle_bg, mms_bg_dir / "conversation_list_bg.jpg")

    # 4. Assemble final .mtz archive
    out_mtz = ROOT / "releases" / "BlackClover_KRX404_HyperOS_v1.0.mtz"
    out_mtz.parent.mkdir(parents=True, exist_ok=True)

    modules = [
        "icons",
        "lockscreen",
        "com.android.systemui",
        "com.android.contacts",
        "com.android.mms",
        "com.android.settings",
        "framework-res",
    ]

    with zipfile.ZipFile(out_mtz, "w", compression=zipfile.ZIP_STORED) as mtz:
        # Root description.xml
        mtz.write(ROOT / "src" / "description.xml", "description.xml")

        # Wallpapers
        mtz.write(final_lock, "wallpaper/default_lock_wallpaper.jpg")
        mtz.write(final_home, "wallpaper/default_wallpaper.jpg")

        # Previews
        for p in sorted((ROOT / "previews").glob("preview_*.jpg")):
            mtz.write(p, f"preview/{p.name}")

        # Module archives (standard MIUI/HyperOS format: ZIP without .zip extension)
        for mod in modules:
            mod_dir = ROOT / "src" / mod
            mod_bytes = zip_dir_to_bytes(mod_dir)
            mtz.writestr(mod, mod_bytes)

    # 5. Verify final .mtz integrity
    with zipfile.ZipFile(out_mtz, "r") as check:
        bad = check.testzip()
        if bad is not None:
            raise RuntimeError(f"Corrupt entry in final .mtz: {bad}")
        entries = check.infolist()

    size_mb = out_mtz.stat().st_size / (1024 * 1024)
    print(f"SUCCESS: Built {out_mtz} ({size_mb:.2f} MB, {len(entries)} top-level entries)")
    for info in entries:
        print(f"  - {info.filename:40s} {info.file_size / 1024:7.1f} KB")


if __name__ == "__main__":
    build()
