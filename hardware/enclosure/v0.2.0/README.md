# V2 — modular design alpha (v0.2.0-design-alpha)

![Exploded V2 assembly, labelled from the actual STL geometry](views/DeepHuman_Arcade_Grip_v2_Exploded.png)

Eleven parts rather than one: separate phone cradle, lower chassis, grip core and inlays, orange bumper, fixed arcade input cap, dummy connector housing and envelope, and phone and PCB-size gauges.

- [V2 release downloads](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/tag/v0.2.0-design-alpha) (the automated build must complete before the assets appear).
- [Detailed engineering specification](../../../docs/spec-v0.2.md)
- [Assembled view](views/DeepHuman_Arcade_Grip_v2_Assembled.png) and [camera opening](views/DeepHuman_Arcade_Grip_v2_Cradle.png).
- [Design source and reproduction instructions](source/README.md).
- [Reference mesh validation](reference/mesh_validation.json), [sampled interference check](reference/assembly_check.json) and [reference checksums](reference/SHA256SUMS.txt).

## What's different

The through-window is nominally 79 mm wide. The phone gauge now includes an assumed, deliberately conservative camera bump, not a measured iPhone camera assembly. We have separated the parts and provided dry-fit alignment geometry, not a tested retention or fastening design. The mock USB housing and fixed button are not electronics. The board gauge is only an abstract envelope.

This is a non-operational mechanical alpha. **No real phone goes in it yet.** Nothing secures a phone or the assembly, and we haven't physically printed or tested it. Print in unmistakably bright gaming colours and keep it at home. No operating input, phone lock, or working USB-C connector is included.

## Reproduce the STL files

From this directory, with Python 3 and NumPy 2.0.2:

```sh
python3 -m pip install numpy==2.0.2
python3 source/build_v2.py
python3 source/check_assembly.py
```

The generated STLs land in `stl/`, in common assembly coordinates and millimetres. See the [engineering specification](../../../docs/spec-v0.2.md) for all eleven part names. The mesh checks are digital topology tests and the assembly check is a sampled analytical check, not physical proof of fit.

Reference hashes record the designer's original local files; a different NumPy/runtime may produce slightly different binary bytes. The GitHub release builder validates its own meshes and includes the hashes of the actual download assets.

The [previous v0.1 files](../v0.1.0/README.md) remain available, unchanged. The keyboard experiment is still the next functional milestone.
