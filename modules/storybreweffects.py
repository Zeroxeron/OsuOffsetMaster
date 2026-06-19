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

EFFECT_TIME_KEYS = {"starttime", "endtime", "start_time", "end_time", "starttiming", "endtiming", "start_timing", "end_timing", "timing", "start", "end", "t1", "t2"}

@catcher
def offset_yaml(fp, offset, outfp):
    fp = Path(fp)
    output_path = Path(outfp) / fp.name
    out = []
    shift_next = False
    with fp.open("r", encoding="utf-8-sig") as f:
        for line in f:
            stripped = line.lstrip()
            if any(stripped.lower().startswith(k + ":") for k in EFFECT_TIME_KEYS):
                shift_next = True
            elif shift_next and stripped.startswith("Value:"):
                value = stripped[6:].strip().strip('"')
                try:
                    value = str(float(value) + offset)
                    if value.endswith(".0"):
                        value = value[:-2]
                except ValueError:
                    pass
                indent = line[:len(line) - len(stripped)]
                line = f'{indent}Value: "{value}"\n'
                shift_next = False
            out.append(line)
    output_path.write_text("".join(out), encoding="utf-8")
    print(f" -> {output_path}")