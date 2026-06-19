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

@catcher
def offset_osb(fp:str|PathLike,offset:int, outfp:str|PathLike):
    path = Path(fp)
    output_path = Path(outfp) / Path(fp).name
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    out = []
    for line in lines:
        if line.startswith(" "):
            parts = line.split(",")
            if len(parts) > 2 and parts[2].strip():
                parts[2] = _shift_number(parts[2].strip(), offset)
            if len(parts) > 3 and parts[3].strip():
                parts[3] = _shift_number(parts[3].strip(), offset)
            out.append(",".join(parts))
            continue
        out.append(line)
    output_path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f" -> {output_path}")

def _shift_number(text: str, offset: float) -> str:
    value = float(text)
    value += offset
    return str(int(value)) if value.is_integer() else str(value)