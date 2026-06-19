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

from os import PathLike
from pathlib import Path
from util.deco import catcher


def _shift_number(text: str, offset: float) -> str:
    value = float(text)
    value += offset
    return str(int(value)) if value.is_integer() else str(value)

@catcher
def offset_osu(fp:str|PathLike, offset:int, outfp:str|PathLike):
    path = Path(fp)
    output_path = Path(outfp) / Path(fp).name
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    out = []
    section = None

    for line in lines:
        stripped = line.strip()

        if stripped in ("[Events]", "[TimingPoints]", "[HitObjects]"):
            section = stripped
            out.append(line)
            continue
        elif stripped.startswith("[") and stripped.endswith("]"):
            section = stripped
            out.append(line)
            continue

        if line.startswith("PreviewTime:"):
            _, value = line.split(":", 1)
            out.append(f"PreviewTime:{_shift_number(value.strip(), offset)}")
            continue

        if line.startswith("Bookmarks:"):
            _, value = line.split(":", 1)
            items = []
            for item in value.split(","):
                item = item.strip()
                items.append(_shift_number(item, offset) if item else item)
            out.append("Bookmarks:" + ",".join(items))
            continue

        if section == "[Events]" and line.startswith(" "):
            parts = line.split(",")
            if len(parts) > 2 and parts[2].strip():
                parts[2] = _shift_number(parts[2].strip(), offset)
            if len(parts) > 3 and parts[3].strip():
                parts[3] = _shift_number(parts[3].strip(), offset)
            out.append(",".join(parts))
            continue

        if section == "[TimingPoints]":
            parts = line.split(",")
            if parts and parts[0].strip():
                parts[0] = _shift_number(parts[0].strip(), offset)
            out.append(",".join(parts))
            continue

        if section == "[HitObjects]":
            parts = line.split(",")
            if len(parts) > 2 and parts[2].strip():
                parts[2] = _shift_number(parts[2].strip(), offset)
            out.append(",".join(parts))
            continue

        out.append(line)
    output_path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f" -> {output_path}")