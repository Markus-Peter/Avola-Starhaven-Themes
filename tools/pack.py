#!/usr/bin/python3
"""Packs a theme for the download section and enters it into index.json.

  pack.py <theme> <folder for the file>

Then: put the file into the release "<theme>-<version>" and merge index.json."""
import hashlib
import json
import sys
import tarfile
from pathlib import Path

here = Path(__file__).resolve().parent.parent
name, out = sys.argv[1], Path(sys.argv[2])
theme = json.loads((here / name / "theme.json").read_text())
file = out / f"{name}-{theme['version']}.tar.gz"


def plain(entry):
    entry.uid = entry.gid = entry.mtime = 0
    entry.uname = entry.gname = ""
    return entry


with tarfile.open(file, "w:gz") as tar:
    tar.add(here / name, arcname=name, filter=plain)
data = file.read_bytes()
index = here / "index.json"
found = json.loads(index.read_text())
found["themes"] = sorted([t for t in found["themes"] if t["id"] != name] + [{
    "id": name, "name": theme["name"], "version": theme["version"], "description": theme["description"],
    "package": f"https://github.com/Markus-Peter/Avola-Starhaven-Themes/releases/download/{name}-{theme['version']}/{file.name}",
    "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}], key=lambda t: t["id"])
index.write_text(json.dumps(found, indent=1, ensure_ascii=False) + "\n")
print(file, len(data))
