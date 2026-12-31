# Avola Starhaven themes

| Theme | What it is |
|---|---|
| `supernova/` | The usual one: an exploding star, 8 backgrounds x 14 accents, a living watch |
| `midgard/` | Earth colours, 12 moving landscapes: northern lights, rain, snow, water |
| `avola/` | The original: calm lines with one line in the accent colour |

Supernova is part of the system; the others are loaded in the settings and can be removed again. They are Starhaven's own copies from Avola-OS-Themes (made with `tools/from-kde.py`);
changes here do not touch the KDE build.

`index.json` goes into the system image, so the image's signature covers the checksums in it. An entry with a `package` can be loaded;
a new theme or version appears with the next system update.
`tools/pack.py` packs a theme and enters it. The settings check the
file against the checksum in `index.json` and take files only from this repository's releases.
