# Version 0.1

**There's a newer one.** [Version 2.1](../v0.2.1/README.md) comes apart, and is drawn for three sizes of iPhone.

Released 1 January 2027. A full-size shape to hold and look at. It hasn't been printed or tested.

![Version 0.1 from two sides, straight from the 3D file](../../../docs/images/v0.1.webp)

## Get the files

| File | What it is | Size |
|---|---|---|
| [Arcade Grip, 21 MB](https://deephuman.studio/files/arcade-grip/Arcade_Grip_Concept_v0.1.stl) | The grip, in one piece | 198 × 92 × 132.69 mm |
| [Fit gauge, 8.6 MB](https://deephuman.studio/files/arcade-grip/iPhone_17_Pro_Max_Fit_Gauge.stl) | A dummy iPhone 17 Pro Max for trying the fit | 163.4 × 78 × 8.75 mm |

They're STL files, and the units are millimetres. They're too big to be comfortable here, so they live on [our site](https://deephuman.studio/fun-projects/arcade-grip#files).

## Before you print

- **Don't put a real phone in it.** Nothing holds it in. Use the fit gauge.
- **Print it in a bright colour and keep it at home.** It's shaped like a gun. Don't carry it in public.
- **Print the fit gauge first.** It's the smaller one, and you can check its size against the table. [The spec](../../../docs/spec-v0.1.md#5-what-to-print-first) has the rest of the steps.

## What we know is wrong with it

- We haven't printed or tested it.
- Nothing keeps the phone in.
- The camera opening is 66 mm wide. That may be too narrow for the bump around the iPhone 17 Pro Max's cameras.
- The gauge has no camera bump and no buttons, so it can fit when a real phone doesn't.
- The trigger is part of the shape and doesn't move.

## For the tinkerers

Run these from this folder. You'll need Python 3.

**Download both files and check they're the originals.** It won't replace a file that's different from ours.

```sh
python3 download_originals.py
```

**Check the files' sizes and shapes.** Download them first.

```sh
pip install -r requirements.txt
python3 verify_release.py
```

**Make the shape yourself.** This can take several minutes.

```sh
pip install -r requirements.txt
python3 generate_arcade_grip.py --out generated
```

The shape comes from Python code, created with AI assistance, and not from a CAD program. Change the numbers in [the script](generate_arcade_grip.py) and you get a different grip. Your copy may not match ours byte for byte, even if you change nothing.

[`SHA256SUMS`](SHA256SUMS) has the fingerprints of the original files. [`mesh_validation.json`](mesh_validation.json) shows they have no holes or broken faces. That doesn't mean they'll print well, fit or be strong enough.

Licence: [CC BY 4.0](../../../LICENSE.md).
