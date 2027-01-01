#!/usr/bin/env python3
"""Download the two original public v0.1.0 STL files and verify SHA-256."""
from pathlib import Path
from urllib.request import urlopen
import hashlib

HERE = Path(__file__).resolve().parent
BASE = "https://deephuman.studio/files/arcade-grip/"
files = {
    "Arcade_Grip_Concept_v0.1.stl": (20992284, "00725588652566c79ec369cec398e34ebb4ff366d0be3043e94c14746ccfebb8"),
    "iPhone_17_Pro_Max_Fit_Gauge.stl": (8628684, "4adaaa5b8a008635cb2f8e25d45fcfb988bfb3e18bbc409f614aa0c813e87b5d"),
}
for name, (size, sha) in files.items():
    path = HERE / name
    if path.exists():
        if path.stat().st_size != size or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            raise SystemExit(f"Refusing to overwrite different file: {path}")
        print(f"Verified existing {name}")
        continue
    with urlopen(BASE + name, timeout=60) as response:
        data = response.read(size + 1)
    if len(data) != size or hashlib.sha256(data).hexdigest() != sha:
        raise SystemExit(f"Unexpected size/hash: {name}; nothing saved")
    with path.open("xb") as out:
        out.write(data)
    print(f"Downloaded and verified {name}")
