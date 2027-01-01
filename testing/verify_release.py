#!/usr/bin/env python3
"""Verify the immutable v0.1.0 binary STL release files and dimensions."""
from pathlib import Path
import hashlib
import struct
import numpy as np

release = Path(__file__).resolve().parents[1] / "hardware" / "enclosure" / "v0.1.0"
expected_bounds = {
    "Arcade_Grip_Concept_v0.1.stl": (198.0, 92.0, 132.69),
    "iPhone_17_Pro_Max_Fit_Gauge.stl": (163.4, 78.0, 8.75),
}
checksums = dict((line.split()[1], line.split()[0]) for line in (release / "SHA256SUMS").read_text().splitlines())
assert set(checksums) == set(expected_bounds)
for filename, bounds in expected_bounds.items():
    path = release / filename
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == checksums[filename], f"{filename}: incorrect SHA-256"
    count = struct.unpack_from("<I", data, 80)[0]
    assert len(data) == 84 + 50 * count, f"{filename}: invalid binary STL length"
    triangles = np.frombuffer(data, dtype=np.dtype([("n", "<f4", (3,)), ("v", "<f4", (3, 3)), ("a", "<u2")]), offset=84, count=count)
    v = triangles["v"]
    assert np.isfinite(v).all(), f"{filename}: non-finite vertex"
    assert np.allclose(np.ptp(v.reshape(-1, 3), axis=0), bounds, atol=0.03), f"{filename}: bounding dimensions differ"
    assert np.all(np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) > 0), f"{filename}: degenerate triangles"
    print(f"PASS {filename}: SHA-256, STL length, dimensions and nondegenerate triangles ({count:,})")
