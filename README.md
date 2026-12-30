# Avola Starhaven themes

| Theme | What it is |
|---|---|
| `supernova/` | The usual one: an exploding star, 8 backgrounds x 14 accents, a living watch |
| `midgard/` | Earth colours, 12 moving landscapes: northern lights, rain, snow, water |
| `avola/` | The original: calm lines with one line in the accent colour |

All three come with the system. They are Starhaven's own copies from Avola-OS-Themes (made with `tools/from-kde.py`);
changes here do not touch the KDE build.

`index.json` is what "Look for new themes" in the settings reads. An entry with a `package` can be loaded.
`tools/pack.py` packs a theme and enters it. There is no signing key for themes yet: the settings check the
file against the checksum in `index.json` and take files only from this repository's releases.
