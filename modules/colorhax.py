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

import json
from os import PathLike
from pathlib import Path
from util.deco import catcher

def shift_times(obj, offset:int):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("Time", "time") and isinstance(v, (int, float)):
                obj[k] = v + offset
            else:
                shift_times(v, offset)
    elif isinstance(obj, list):
        for item in obj:
            shift_times(item, offset)

@catcher
def offset_json(fp:str|PathLike, offset:int, outfp:str|PathLike):
    output_path = Path(outfp) / Path(fp).name
    with Path(fp).open("r", encoding="utf-8") as f:
        data = json.load(f)
    shift_times(data, offset)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f" -> {output_path}")