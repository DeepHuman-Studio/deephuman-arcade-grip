# Version 2.2

Released 2 January 2027. We broke the finger loop in version 2.1, and this fixes it. It hasn't been printed or tested.

![A slice through the finger loop in both versions. In 2.1 there's a gap at the front. In 2.2 the loop is joined up again](views/V2.2_Loop_Section.png)

*The grip sliced down the middle. Version 2.1's camera opening cut straight through the front of the loop. Oops.*

![The three sizes side by side, with empty phone trays: iPhone 17, iPhone 17 Pro and iPhone 17 Pro Max](views/V2.2_Cradle_Comparison.png)

## Get the files

**Already have version 2.1?** You only need [the new body](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Common_Chassis.zip) (10 MB). Nothing else has changed.

**Starting fresh, the easy way:** [download everything](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Complete.zip) (63 MB). You get all three trays, the other nine parts, the pictures and the code.

**Or just get what you need:**

1. Pick the tray for your phone.

   | Your phone | Tray | Size |
   |---|---|---|
   | iPhone 17 | [Download](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_iPhone_17_Cradle.zip) | 8.8 MB |
   | iPhone 17 Pro | [Download](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_iPhone_17_Pro_Cradle.zip) | 8.1 MB |
   | iPhone 17 Pro Max | [Download](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_iPhone_17_Pro_Max_Cradle.zip) | 7.9 MB |

2. Get [the new body](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Common_Chassis.zip) (10 MB). It works with all three trays.
3. Get [the other eight parts](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Reused_V2_Parts.zip) (27.9 MB). If you already have version 2, skip this. They're exactly the same.

The code and check results are also [on their own](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.2-design-alpha/DeepHuman_Arcade_Grip_v2.2_Source_and_Validation.zip) (0.2 MB). They're ZIP files with STL files inside, and the units are millimetres. [The release page](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/tag/v0.2.2-design-alpha) has them all too.

## Before you print

- **Don't put a real phone in it.** Nothing holds it in.
- **Print it in bright colours and keep it at home.** It's shaped like a gun. Don't carry it in public. The dark colours in our pictures are only for show.
- **Never push the dummy plug into a phone.** Part 09 is a solid lump that shows where a plug would go.

### You need a dummy phone

This version doesn't come with one. [Satyr's iPhone 17 models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) are the ones we used for the sizes. They're Satyr's work, and their licence doesn't allow commercial use.

## What's better than version 2.1

- The finger loop is attached at both ends. We moved the front of it back, out of the way of the cameras.
- The camera opening goes all the way down through the body. In version 2.1, the body hid part of it on the iPhone 17 and 17 Pro.
- The checks now look for both of those problems, so we can't make the same mistake twice without noticing.

## What we know is wrong with it

- We haven't printed or tested it.
- Nothing keeps the phone in.
- Nothing locks the parts together. They have tabs that line them up, and that's all.
- The trigger doesn't move, and there are no electronics.
- The finger loop is smaller than before. We don't know if it's comfortable, or strong enough.
- The grip hides the edges of a wide camera view. The view is clear up to 25° from straight ahead, in every direction we checked. From 30° on, something gets in the way. An iPhone's main camera sees wider than that, so the edges of its picture will probably be hidden. We need to try it in a game to see if that matters.
- We haven't checked the sizes against real iPhones.
- We don't know if you can reach the phone's side buttons.
- The gaps between the parts are a guess. They may be too tight or too loose on your printer.

## What the checks found

All of this is on screen, using sample points. It doesn't tell you if it'll print well, or if a real phone fits.

| Check | iPhone 17 | iPhone 17 Pro | iPhone 17 Pro Max |
|---|---:|---:|---:|
| Blocked spots in the camera opening, version 2.1 | 9 of 4,709 | 607 of 13,573 | 0 of 14,468 |
| Blocked spots in the camera opening, version 2.2 | 0 | 0 | 0 |
| Blocked directions 25° from straight ahead, version 2.1 | 10 | 21 | 3 |
| Blocked directions 25° from straight ahead, version 2.2 | 0 | 0 | 0 |
| Spots where the phone model hits the grip by more than 0.1 mm | 0 of 375,256 | 0 of 504,924 | 0 of 513,702 |
| Parts running into each other | 0 | 0 | 0 |

All twelve parts are in one piece each, with no holes or broken faces. Version 2.1 passed that check too, because a loop that's attached at one end is still one piece. That's how we missed it.

The camera positions are estimates from Satyr's models, not Apple's drawings. Here are [the full camera results](validation/local_clearance_summary.json) and [the fit results](validation/local_fit_summary.json).

## For the tinkerers

Run these from this folder, with Python 3.

```sh
python3 -m pip install -r requirements.txt
python3 source/build_v22.py
python3 source/build_v2_base.py --out v2-base --part 03 04 05 06 07 08 09 11
python3 source/check_public_assembly.py
python3 source/check_clearance.py
python3 source/render_loop_section.py
```

The new parts land in `stl/` and the other eight in `v2-base/`. They're saved in the position they'd have when put together, so import them without re-centring them, and use only one tray at a time.

What moved: the front edge of the loop is at X = 122 mm, and was at 134 mm. It slopes back towards the bottom. The camera opening starts at X = 124.5 mm, as before.

To repeat the phone checks, you need your own copies of Satyr's models, with their original file names. Put them in a folder, and run these after the commands above:

```sh
python3 source/import_phones.py path/to/the/models references
python3 source/check_v22.py --base-stl v2-base
python3 source/check_clearance.py --references references --out validation/private_clearance.json
```

## Thank you, Satyr

[Satyr](https://www.printables.com/@Satyr) made the [iPhone 17 models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) we took our sizes from, and shared them with everyone. Neither the models nor any pictures of them are in this project. They stay under their own licence, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Satyr hasn't endorsed the grip.

Licence for the grip: [CC BY 4.0](../../../LICENSE.md).
