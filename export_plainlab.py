"""Package the new-build model as the public viewer at plainlab/house.

Run: python3 export_plainlab.py DEST   (after build_house.py -- --new-build)
Copies only what the viewer needs. Quotes, prices and installer names stay out.
"""
import json
import re
import shutil
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "dist" / "new-build"
PRIVATE = re.compile(r"sinpower|contract|vnd|manhtai", re.I)

PAGE_EDITS = [
    ("https://manhtai.github.io/house/", "https://plainlab.github.io/house/"),
    ("<h1>House 3D model</h1>", "<h1>House 3D model · new build</h1>"),
    ("Cable routes (click one for length)", "Cable routes, concealed (click one for length)"),
    ("cables: [[27, 17, 14], [15, 2.5, 4.5]]", "cables: [[13, 31, 7.5], [12.5, 2.5, 6]]"),
]


def main(dest):
    (dest / "web").mkdir(parents=True, exist_ok=True)
    (dest / "assets").mkdir(exist_ok=True)

    page = (ROOT / "index.html").read_text()
    for old, new in PAGE_EDITS:
        assert page.count(old) == 1, old
        page = page.replace(old, new)

    d = json.loads((SRC / "house_data.json").read_text())
    data = {"coordinates": {"north_bearing_of_plus_x_deg": d["coordinates"]["north_bearing_of_plus_x_deg"]}}
    data |= {k: d[k] for k in ("levels", "grid_axes_x", "solar_candidate_surfaces", "cable_routes")}
    data["objects"] = [{k: o[k] for k in ("name", "kind", "bbox")} for o in d["objects"]
                       if o["kind"] in ("obstruction", "ac_outdoor_unit")]
    text = json.dumps(data, ensure_ascii=False, indent=1)

    glb = (SRC / "house.glb").read_bytes()
    glb_json = glb[20:20 + struct.unpack("<I", glb[12:16])[0]].decode()
    for name, body in (("index.html", page), ("house_data.json", text), ("house.glb", glb_json)):
        hit = PRIVATE.search(body)
        assert not hit, f"private detail in {name}: {body[max(0, hit.start() - 60):hit.end() + 60]}"

    (dest / "index.html").write_text(page)
    (dest / "web" / "house_data.json").write_text(text)
    (dest / "web" / "house.glb").write_bytes(glb)
    shutil.copy(ROOT / "assets" / "hero-aerial.webp", dest / "assets")
    (dest / ".nojekyll").touch()


main(Path(sys.argv[1]))
