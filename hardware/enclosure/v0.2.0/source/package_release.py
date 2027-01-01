#!/usr/bin/env python3
"""Package locally regenerated validated STLs and documentation into release archives."""
import hashlib
import json
from pathlib import Path
import zipfile

BASE = Path(__file__).resolve().parents[1]
REPO = BASE.parents[2]
DIST = REPO / "dist"
DIST.mkdir(exist_ok=True)
STL = BASE / "stl"
records = json.loads((STL / "mesh_validation.json").read_text())
assert len(records) == 11 and all(x["watertight"] and x["connected_components"] == 1 for x in records.values())
assert not json.loads((STL / "assembly_check.json").read_text())["overlaps"], "sampled overlap"
assets = sorted(STL.glob("*.stl"))
assert len(assets) == 11
(STL / "SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in assets))
docs = [(BASE / "README.md", "README.md"), (REPO / "docs" / "spec-v0.2.md", "Engineering_Spec.md"),
        (REPO / "LICENSES" / "CC-BY-4.0.txt", "LICENSES/CC-BY-4.0.txt")]
docs += [(p, "stl/" + p.name) for p in sorted(STL.iterdir()) if p.suffix in (".json",".txt")]
docs += [(p, "source/" + p.name) for p in sorted((BASE / "source").iterdir()) if p.suffix in (".py",".cpp",".md")]
docs += [(p, "views/" + p.name) for p in sorted((BASE / "views").iterdir()) if p.suffix in (".png",".txt")]
groups = [
    ("01_Chassis", {"01"}),
    ("02_Cradle_Phone_Gauge", {"02", "10"}),
    ("03_Grip_Core", {"03"}),
    ("04_Grip_Inlays", {"04", "05"}),
    ("05_Accessories_and_Docs", {"06", "07", "08", "09", "11"}),
]
def archive(name, meshfiles, extra):
    p = DIST / ("DeepHuman_Arcade_Grip_v2_" + name + ".zip")
    with zipfile.ZipFile(p, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for f in meshfiles: z.write(f, "DeepHuman_Arcade_Grip_v2/stl/" + f.name)
        for f, target in extra: z.write(f, "DeepHuman_Arcade_Grip_v2/" + target)
    with zipfile.ZipFile(p) as z: assert z.testzip() is None
    print(p, p.stat().st_size)
archive("Prototype_Pack", assets, docs)
for name, ids in groups:
    selected = [p for p in assets if p.name[:2] in ids]
    archive(name, selected, docs if name.startswith("05") else [])
