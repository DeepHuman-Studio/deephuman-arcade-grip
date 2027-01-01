# Testing and validation

## Current evidence
The two released STL meshes were checked programmatically for topology and dimensional envelopes. They have not been physically printed, fitted, retained, dropped, or game tested.

| ID | Test | Status / pass criteria |
|---|---|---|
| CAD-01 | File integrity | Passed for original copies: match release SHA256SUMS |
| CAD-02 | Mesh topology | Generator check passed; see mesh_validation.json |
| PRINT-01 | Slicer and dummy gauge | Pending: dimensional checks and support review |
| FIT-01 | Phone fit and optical clearance | Pending: measure actual model; dummy with camera bump; no real phone before retention |
| INPUT-01 | Standard wired input | Pending: input detection on actual target OS |
| INPUT-02 | Press/release, repeated events, reconnect | Pending: verify no lost or duplicate intended actions; fallback available |
| TRACK-01 | Flat-phone aiming | Pending: compare baseline and test orientation; record measurements |
| PERF-01 | End-to-end game input and display latency | Pending: repeatable protocol; report distribution and device/TV configuration |
| SAFE-01 | Device retention and structural durability | Pending: dummy-first testing and review before any motion with a real phone |

Keep a dated record with model and OS, application version, environment, trial count, measured values and failures. Avoid publishing personal data. Do not label a result passed until supporting evidence is available.

## Re-run the release integrity checks

First fetch the originals using `python3 hardware/enclosure/v0.1.0/download_originals.py`. From the repository root, install NumPy using the enclosure requirements file, then run `python3 testing/verify_release.py`. This verifies the released mesh bytes, binary STL structure, dimensions and nondegenerate triangles; it is not a physical or structural validation.
