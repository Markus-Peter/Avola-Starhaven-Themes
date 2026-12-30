#!/usr/bin/python3
"""Made Avola and Midgard from the KDE system's themes (30 December 2026). Kept to show how.

  from-kde.py avola   <Avola-OS-Themes checkout>
  from-kde.py midgard <unpacked midgard .gtheme folder>
"""
import json
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops

here = Path(__file__).resolve().parent.parent
SIZES = ["3840x2160", "2560x1600", "3440x1440", "5120x1440", "1440x2560"]


def layer(picture, accent, ground):
    """picture = base + accent x layer. How much of the accent is in a pixel shows in red minus blue."""
    r, g, b = picture.split()
    full = accent[0] - accent[2] - ground
    part = ImageChops.subtract(r, b, 1, -ground).point(lambda v: min(255, round(v * 255 / full)))
    rest = [ImageChops.subtract(c, part.point(lambda v, a=a: round(v * a / 255))) for c, a in zip((r, g, b), accent)]
    return Image.merge("RGB", rest), part


def avola(source):
    out = here / "avola"
    shutil.rmtree(out, ignore_errors=True)
    names = {"arches": "Arches", "folded": "Folded", "ripples": "Ripples", "thread": "Thread"}
    for kind in names:
        old = source / "dist/avola/wallpapers" / f"avola-{kind}" / "contents"
        new = out / "wallpapers" / f"avola-{kind}" / "contents"
        for mode, folder, accent, ground in (("dark", "images_dark", (0xE6, 0xC1, 0x5A), -5), ("light", "images", (0xB0, 0x8A, 0x1E), -3)):
            (new / folder).mkdir(parents=True)
            (new / "accent" / mode).mkdir(parents=True)
            for size in SIZES:
                base, part = layer(Image.open(old / folder / f"{size}.jpg").convert("RGB"), accent, ground)
                base.save(new / folder / f"{size}.jpg", quality=92)
                part.save(new / "accent" / mode / f"{size}.jpg", quality=92)
        (new / "scene.json").write_text(json.dumps({"format": "accent-layer-1", "name": names[kind], "sizes": SIZES}, indent=1) + "\n")
    surfaces, accents = [], []
    for slug in ["avola", "gold", "silver", "copper", "ember", "bloodmoon", "aurora", "glacier", "moss"]:
        p = json.loads((source / "palettes" / f"{slug}.json").read_text())
        accent = "gold" if slug in ("avola", "gold") else slug
        surface = {"id": slug, "name": p["title"], "accent": accent}
        for mode in ("dark", "light"):
            c = p[mode]
            surface[mode] = {"s": c["bg_color"], "t": c["text_tint"], "l": c["secondary_container_bg"], "card": c["primary_container_bg"]}
        surfaces.append(surface)
        if slug != "gold":
            accents.append({"id": accent, "name": {"avola": "Avola gold"}.get(slug, p["title"]), "dark": p["dark"]["accent"], "light": p["light"]["accent"]})
    accents += [{"id": i, "name": n, "dark": d, "light": d} for i, n, d in
                (("royal", "Royal blue", "#2556C9"), ("emerald", "Emerald", "#1F9D6B"), ("crimson", "Crimson", "#C8323C"))]
    (out / "theme.json").write_text(json.dumps({
        "id": "avola", "name": "Avola", "version": "2026.12.1",
        "description": "The original: calm arches, folded paper, ripples and a thread, with one line in your accent colour.",
        "style": {"wallpapers": {"format": "accent-layer-1", "kinds": list(names), "watch": False}},
        "colours": {"format": "colour-lists-1", "default": {"surface": "avola", "accent": "gold"},
                    "status": {"dark": {"w": "#F29E4C", "e": "#E5484D"}, "light": {"w": "#A65C00", "e": "#B42A33"}},
                    "surfaces": surfaces, "accents": accents}}, indent=1, ensure_ascii=False) + "\n")


def midgard(source):
    out = here / "midgard"
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(source / "parts/wallpapers", out / "wallpapers", ignore=shutil.ignore_patterns("metadata.json", "motion"))
    # Qt multiplies colours with the transparency, so the movement map becomes two solid pictures.
    for old in sorted((source / "parts/wallpapers").glob("*/contents/motion/*/*.png")):
        new = out / "wallpapers" / old.relative_to(source / "parts/wallpapers").parent
        new.mkdir(parents=True, exist_ok=True)
        r, g, b, a = Image.open(old).convert("RGBA").split()
        Image.merge("RGB", (r, g, b)).save(new / f"{old.stem}-rgb.png", optimize=True)
        a.save(new / f"{old.stem}-a.png", optimize=True)
    shutil.copytree(source / "parts/cursors/midgard-pointer-template", out / "pointer")
    shutil.copytree(source / "parts/sounds", out / "sounds")
    shutil.copy(source / "theme.json", out / "theme.json")


def preview(theme, kind, accent):
    """The small picture in the settings."""
    c = here / theme / "wallpapers" / f"{theme}-{kind}" / "contents"
    base = Image.open(c / "images_dark/3840x2160.jpg").convert("RGB").resize((480, 270))
    part = Image.open(c / "accent/dark/3840x2160.jpg").convert("L").resize((480, 270))
    add = Image.merge("RGB", [part.point(lambda v, a=a: round(v * a / 255)) for a in accent])
    ImageChops.add(base, add).save(here / theme / "preview.jpg", quality=88)


if __name__ == "__main__":
    {"avola": avola, "midgard": midgard}[sys.argv[1]](Path(sys.argv[2]))
    preview("avola", "arches", (0xE6, 0xC1, 0x5A)) if sys.argv[1] == "avola" else preview("midgard", "aurora", (0xA8, 0xC9, 0x8A))
    preview("supernova", "shockwave", (0xE5, 0x38, 0x3B))
