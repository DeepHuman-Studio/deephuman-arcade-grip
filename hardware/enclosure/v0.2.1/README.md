# Version 2.1

**Get [version 2.2](../v0.2.2/README.md) instead.** This one has a broken finger loop. If you've already printed the trays and the other parts, you only need the new body.

Released 1 January 2027, about half an hour after version 2. It now comes in three iPhone sizes. It hasn't been printed or tested.

![The three sizes side by side, with empty phone trays: iPhone 17, iPhone 17 Pro and iPhone 17 Pro Max](views/V2.1_Cradle_Comparison.png)

## Get the files

**The easy way:** [download everything](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Complete.zip) (63 MB). You get all three trays, the other nine parts, the pictures and the code.

**Or just get what you need:**

1. Pick the tray for your phone.

   | Your phone | Tray | Size |
   |---|---|---|
   | iPhone 17 | [Download](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_iPhone_17_Cradle.zip) | 8.8 MB |
   | iPhone 17 Pro | [Download](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_iPhone_17_Pro_Cradle.zip) | 8.1 MB |
   | iPhone 17 Pro Max | [Download](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_iPhone_17_Pro_Max_Cradle.zip) | 7.9 MB |

2. Get [the new body](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Common_Chassis.zip) (9.8 MB). It works with all three trays.
3. Get [the other eight parts](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Reused_V2_Parts.zip) (27.9 MB). If you already have version 2, skip this. They're exactly the same.

The code and check results are also [on their own](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.1-design-alpha/DeepHuman_Arcade_Grip_v2.1_Source_and_Validation.zip) (0.1 MB). They're ZIP files with STL files inside, and the units are millimetres. [The release page](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/tag/v0.2.1-design-alpha) has them all too. To see what each part is, look at [version 2 pulled apart](../v0.2.0/README.md).

## Before you print

- **Don't put a real phone in it.** Nothing holds it in.
- **Print it in bright colours and keep it at home.** It's shaped like a gun. Don't carry it in public. The dark colours in our pictures are only for show.
- **Never push the dummy plug into a phone.** Part 09 is a solid lump that shows where a plug would go.

### You need a dummy phone

This version doesn't come with one. [Satyr's iPhone 17 models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) are the ones we used for the sizes. They're Satyr's work, and their licence doesn't allow commercial use.

## What's better than version 2

- There's a tray for each phone, with a camera opening in the right place for it.
- The opening under the body is longer, so one body suits all three.
- The trays have dips at the sides for the phone's buttons.
- The phone sizes come from detailed 3D models. In version 2, the camera bump was a guess.

## What we know is wrong with it

- We haven't printed or tested it.
- Nothing keeps the phone in.
- Nothing locks the parts together. They have tabs that line them up, and that's all.
- The bigger camera opening cut through the front of the finger loop. It's only attached at the back now, so it could snap easily. Version 2's loop was whole.
- The trigger doesn't move, and there are no electronics.
- We haven't checked the sizes against real iPhones.
- We don't know if the cameras can see enough through the openings. On the iPhone 17 and 17 Pro, the body may hide a little at the back of the view. The Pro Max has more room.
- We don't know if you can reach the phone's side buttons.
- The gaps between the parts are a guess. They may be too tight or too loose on your printer.

## The sizes we used

Measured from Satyr's models, in millimetres. They aren't Apple's figures. If you have one of these phones and a ruler, [tell us if we're wrong](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues).

| Phone | Length × width, with buttons | Thickness, about | Thickness with the cameras |
|---|---:|---:|---:|
| iPhone 17 | 149.579 × 72.277 | 7.948 | 11.397 |
| iPhone 17 Pro | 150.076 × 72.694 | 8.752 | 13.182 |
| iPhone 17 Pro Max | 163.496 × 78.816 | 8.748 | 13.182 |

## For the tinkerers

Run these from this folder, with Python 3.

```sh
python3 -m pip install -r requirements.txt
python3 source/build_v21.py
python3 source/build_v2_base.py --out v2-base --part 03 04 05 06 07 08 09 11
python3 source/check_public_assembly.py
```

The new parts land in `stl/` and the other eight in `v2-base/`. They're saved in the position they'd have when put together, so import them without re-centring them, and use only one tray at a time.

GitHub built the downloads from this same code and checked them for holes, broken faces and parts running into each other. We also checked the three phone models against the grip on our own computer, at between 375,000 and 514,000 points each, and [none of them hit it](validation/local_fit_summary.json) by more than 0.1 mm. That's all on screen. It doesn't tell you if it'll print well, or if a real phone fits.

To repeat the phone check, you need your own copies of Satyr's models, with their original file names. Put them in a folder, and run these after the commands above:

```sh
python3 source/import_phones.py path/to/the/models references
python3 source/check_v21.py --base-stl v2-base
```

## Thank you, Satyr

[Satyr](https://www.printables.com/@Satyr) made the [iPhone 17 models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) we took our sizes from, and shared them with everyone. We turned and moved our own private copies to line them up, and didn't change their size. Neither the models nor any pictures of them are in this project. They stay under their own licence, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Satyr hasn't endorsed the grip.

Licence for the grip: [CC BY 4.0](../../../LICENSE.md).
