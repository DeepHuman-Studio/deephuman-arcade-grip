# Version 2.1 – iPhone 17 family (design alpha)

Three size-specific cradles on the same Arcade Grip chassis. This revision is a digital, non-operational form-and-fit study. It has not been printed or physically tested.

![The three empty cradles, drawn from the actual enclosure meshes](views/V2.1_Cradle_Comparison.png)

## Download

The [v0.2.1 design-alpha release](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/tag/v0.2.1-design-alpha) contains these ZIPs. All dimensions are in millimetres. Choose one of the three upper cradle parts (02).

| Download | Contents |
|---|---|
| [Complete pack](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Complete.zip) | All four new and eight reused parts, source, pictures, documentation and validation |
| [Common chassis](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Common_Chassis.zip) | Revised part 01 |
| [iPhone 17 cradle](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_iPhone_17_Cradle.zip) | Part 02 for iPhone 17 |
| [iPhone 17 Pro cradle](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_iPhone_17_Pro_Cradle.zip) | Part 02 for iPhone 17 Pro |
| [iPhone 17 Pro Max cradle](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_iPhone_17_Pro_Max_Cradle.zip) | Part 02 for iPhone 17 Pro Max |
| [Reused V2 parts](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Reused_V2_Parts.zip) | Parts 03–09 and 11; unnecessary if you already have V2 |
| [Source and validation](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Source_and_Validation.zip) | Editable geometry, documents, actual empty-cradle render and validation |

The phone is not part of the printable grip. Use a separately sourced dummy for fit trials. See [Satyr's original models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) for non-commercial reference use. We do not distribute those models.

## What's changed

- Revised common lower chassis with an enlarged through-window for the different camera locations.
- Dedicated cradle dimensions and camera clearance for the iPhone 17, 17 Pro and 17 Pro Max.
- Shallow side-button reliefs. Actual finger access is not yet verified.
- Eight unchanged V2 parts: grip core, side panels, orange nose, fixed input cap, dummy dock, dummy plug and dummy PCB envelope.
- The approximate V2 phone dummy is no longer included in this release. The eventual accessory will hold a real iPhone after retention and fit are properly engineered.

## Measured from the separate reference meshes

| Model | Length × width incl. buttons (mm) | Approximate body thickness (mm) | Full depth incl. camera (mm) |
|---|---:|---:|---:|
| iPhone 17 | 149.579 × 72.277 | 7.948 | 11.397 |
| iPhone 17 Pro | 150.076 × 72.694 | 8.752 | 13.182 |
| iPhone 17 Pro Max | 163.496 × 78.816 | 8.748 | 13.182 |

These are measured reference-model envelopes, not Apple-certified dimensions. Local digital study sampled 375,256 / 504,924 / 513,702 device-surface points respectively against the design fields; there were no sampled penetrations beyond 0.1 mm. All four new enclosure meshes passed manifold, single-component, orientation, degeneracy and signed-volume checks. Public CI regenerates the new and reused enclosure parts and samples part overlaps; it does not fetch or test the phone models. See the [local fit summary](validation/local_fit_summary.json).

## Before printing

**Do not place a real phone in the design alpha.** Nothing secures it and the parts do not have validated fasteners. The input cap is fixed and the plug and PCB are inert dummies. Do not insert the dummy plug into any phone. Print in unmistakably bright arcade colours and keep it at home. Actual retention, optical field of view, strength, physical fit, button access, port alignment, electronic function, assembly path and print tolerances are unverified. A clear camera opening does not prove optical performance.

## For tinkerers

Using Python 3 and NumPy, from this version folder:

```sh
python3 -m pip install -r requirements.txt
python3 source/build_v21.py
python3 source/build_v2_base.py --out v2-base --part 03 04 05 06 07 08 09 11
python3 source/check_public_assembly.py
```

All meshes share assembly coordinates. Choose one 02 cradle only. The optional helper `source/import_phones.py` aligns separately acquired reference models to the same assembly datum; the source filenames should match the originals. Optional `source/check_v21.py --base-stl v2-base` requires those references, which are not bundled. It writes a local study report, not necessary for the public geometry build.

## Thank you, Satyr

A huge thank you to [Satyr](https://www.printables.com/@Satyr) for these amazing [iPhone 17 lineup models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files). We used them only for sizing and clearance in private exploratory CAD. Our private copies were rotated and translated without scaling and their facet normals recalculated. The original source and its [CC BY-NC 4.0 licence](https://creativecommons.org/licenses/by-nc/4.0/) remain separate from the DeepHuman enclosure files. Neither the third-party meshes nor renders depicting them are included in this public release. No endorsement is implied.

Original DeepHuman enclosure and associated source: [CC BY 4.0](../../../LICENSE.md). [Older V2 release](../v0.2.0/README.md) remains unchanged.
