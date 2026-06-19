# ----------------------------------------------------
# Osu Offset Master
# ----------------------------------------------------
# Copyright (c) 2026 x_Kiva_x / Mulciber
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.

import sys
from pathlib import Path
from modules.beatmap import offset_osu
from modules.colorhax import offset_json
from modules.storyboard import offset_osb
from modules.storybreweffects import offset_yaml
from modules.subtitles import offset_srt

SCRIPT_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent
VALID_EXTS : dict = {".osu": "Osu! beatmap", ".osb": "Osu! storyboard", ".json": "Mapping tools colorhax configs", ".yaml" : "Storybrew script configs", ".srt": "Subtitles"}

def proceed(filepaths, tdiff):
    print(f"Working on {len(filepaths)} file(s) [{tdiff} ms]:")
    for entry in filepaths:
        path = Path(entry)
        if not path.exists():
            print(f" - {path} : File no longer exist!")
            continue
        ext = path.suffix.lower()
        if ext not in VALID_EXTS.keys():
            print(f" - {path.name} : Unsupported file!")
            continue
        if ext == ".osb":offset_osb(path, tdiff, SCRIPT_DIR)
        elif ext == ".json":offset_json(path, tdiff, SCRIPT_DIR)
        elif ext == ".osu":offset_osu(path, tdiff, SCRIPT_DIR)
        elif ext == ".yaml":offset_yaml(path, tdiff, SCRIPT_DIR)
        elif ext == ".srt":offset_srt(path, tdiff, SCRIPT_DIR)


if __name__ == "__main__":
    files = [Path(p) for p in sys.argv[1:]]
    if not files:
        print("OsuOffsetMaster by Mulciber, 2026")
        print("")
        print("Drag any files here to offset them.")
        print("-----------")
        print(f"Supported:")
        [print(f' {k:5} | {d}') for k,d in VALID_EXTS.items()]
        input("-----------")
        raise SystemExit(0)
    offset_raw = input("Move everything (ms): ").strip()
    try: offset = int(offset_raw)
    except ValueError:
        print(f"Invalid offset: {offset_raw!r}")
        input("-----------")
        raise SystemExit(1)
    proceed(files, offset)
    input("-----------\nDone!")