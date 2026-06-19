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

from pathlib import Path
from util.deco import catcher

def _shift_time(s, offset):
    total = (int(s[:2]) * 3600000 +int(s[3:5]) * 60000 +int(s[6:8]) * 1000 +int(s[9:12]) + offset)
    sign = "-" if total < 0 else ""
    total = abs(total)
    h, rem = divmod(total, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{sign}{h:02}:{m:02}:{s:02},{ms:03}"

@catcher
def offset_srt(fp, offset, outfp):
    fp = Path(fp)
    output_path = Path(outfp) / fp.name
    out = []
    with fp.open("r", encoding="utf-8-sig") as f:
        for line in f:
            if " --> " in line:
                start, end = line.rstrip("\n").split(" --> ")
                line = f"{_shift_time(start, offset)} --> {_shift_time(end, offset)}\n"
            out.append(line)
    output_path.write_text("".join(out), encoding="utf-8")
    print(f" -> {output_path}")