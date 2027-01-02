# Version 2.2 — finger-loop and camera clearance repair

2 January 2027 · Design alpha · Inert form-and-fit model, not yet printed or physically tested.

![V2.1 and V2.2 centre-plane sections showing the restored front loop attachment](views/V2.2_Loop_Section.png)

![Three empty cradles, iPhone 17, 17 Pro and 17 Pro Max](views/V2.2_Cradle_Comparison.png)

## What changed

V2.1's lower-chassis camera cutout severed the front of the integral finger loop and stopped at Z=87 mm, leaving material below the camera window. V2.2 rebuilds the loop before applying the camera cut. The forward strut is moved rearwards (nominal front edge X=122 mm instead of X=134 mm), with a tapered lower section. The widened common opening now spans the entire chassis height. The rear join, deck split, key pockets, tabs, grip, and other interfaces are retained.

**Only the lower chassis geometry changes.** The three V2.1 device-specific cradle designs and the eight V2 parts are unchanged. If you have those files, just replace part 01. The front opening is narrower than V2.1's intentional outline; comfort and strength still need checking with a printed dummy assembly.

## Get the files

- [Common chassis only](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Common_Chassis.zip) — replace part 01.
- [Complete pack](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Complete.zip) — all three cradles, common parts, source and validation.
- [Source and validation](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Source_and_Validation.zip).

[All release files](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/tag/v0.2.2-design-alpha). Keep the parts in their shared millimetre assembly coordinates and use one cradle at a time. V2.1 remains available separately.

## Digital validation

| Test | iPhone 17 | iPhone 17 Pro | iPhone 17 Pro Max |
|---|---:|---:|---:|
| Blocked sampled cradle-opening columns, V2.1 | 9 / 4,709 | 607 / 13,573 | 0 / 14,468 |
| Blocked sampled cradle-opening columns, V2.2 | 0 / 4,709 | 0 / 13,573 | 0 / 14,468 |
| Blocked sampled directions at 25° half-angle, V2.1 | 10 | 21 | 3 |
| Blocked sampled directions at 25° half-angle, V2.2 | 0 | 0 | 0 |
| Blocked camera-reference normal columns, V2.2 | 0 / 7,786 | 0 / 16,886 | 0 / 16,787 |
| Phone surface samples penetrating a part >0.10 mm | 0 / 375,256 | 0 / 504,924 | 0 / 513,702 |
| Part pair overlap hits | 0 | 0 | 0 |

All twelve generated meshes are watertight, consistently wound and have one connected component each. The loop regression checks sampled solid continuity down both roots, across its lower bridge and through the deck, and verifies that the centre of the opening remains empty. A connected-component count alone would not have caught V2.1's broken front root.

The camera check projects the nominal rounded cradle opening through every assembled part on a 0.5 mm grid. Estimated lens-centre ray samples at 5° half-angle and azimuth increments through 25° (50° full cone, 0.25 mm longitudinal sampling) are unobstructed. **This is not proof of the actual camera's field of view.** The 30°, 45° and 60° half-angle tests still show obstructions; the full camera view, especially ultra-wide mode, may vignette. The measurements are from third-party reference geometry, not camera calibration or Apple drawings. Check camera frames in the actual game before any functional design is released.

See [local clearance results](validation/local_clearance_summary.json) and [local fit results](validation/local_fit_summary.json). These are numerical samples, not exact continuous intersection, material strength, retention, or print tests.

## Reproduce the results

From this directory, with Python 3:

```sh
python3 -m pip install -r requirements.txt
python3 source/build_v22.py
python3 source/build_v2_base.py --out v2-base --part 03 04 05 06 07 08 09 11
python3 source/check_public_assembly.py
python3 source/check_clearance.py
python3 source/render_loop_section.py
```

Optional private reference tests with separately downloaded, correctly named STL files:

```sh
python3 source/import_phones.py path/to/the/models references
python3 source/check_v22.py --base-stl v2-base
python3 source/check_clearance.py --references references --out validation/private_clearance.json
```

The public workflow regenerates the original enclosure STLs and runs the public tests without the third-party device models. Private references, their aligned copies and images are not distributed. Credit: [Satyr's iPhone 17 lineup models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)). The project uses only derived measurements; Satyr has not endorsed the grip.

## Before you print

- **Do not mount a real phone:** no validated retention or locking design. Use a dummy phone.
- Print in bright colours, use at home and do not carry in public.
- The input cap is fixed and the plug is a dummy, not a working connector; never insert it into a phone. No operational control design or electronics is included.
- Printability, front and rear root strength, finger clearance, real-phone sizing, side-button access, actual camera FOV and assembly tolerances remain unverified.

Licence for the grip: [CC BY 4.0](../../../LICENSE.md).
