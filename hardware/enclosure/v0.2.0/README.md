# Version 2

**There's a newer one.** [Version 2.1](../v0.2.1/README.md) has a tray each for the iPhone 17, 17 Pro and 17 Pro Max. It uses eight of the parts on this page.

Released 1 January 2027, a couple of hours after the first one. Now it comes apart. It hasn't been printed or tested.

![Version 2 pulled apart, with all eleven parts numbered and named](views/DeepHuman_Arcade_Grip_v2_Exploded.png)

## Get the files

| Download | What's in it | Size |
|---|---|---|
| [**Everything**](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.0-design-alpha/DeepHuman_Arcade_Grip_v2_Prototype_Pack.zip) | All eleven parts, the pictures, the spec and the code | 50 MB |
| [1. Body](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.0-design-alpha/DeepHuman_Arcade_Grip_v2_01_Chassis.zip) | Part 01 | 8.5 MB |
| [2. Phone tray and dummy phone](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.0-design-alpha/DeepHuman_Arcade_Grip_v2_02_Cradle_Phone_Gauge.zip) | Parts 02 and 10 | 12.9 MB |
| [3. Handle](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.0-design-alpha/DeepHuman_Arcade_Grip_v2_03_Grip_Core.zip) | Part 03 | 9.9 MB |
| [4. Side panels](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.0-design-alpha/DeepHuman_Arcade_Grip_v2_04_Grip_Inlays.zip) | Parts 04 and 05 | 9.8 MB |
| [5. The small parts](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/download/v0.2.0-design-alpha/DeepHuman_Arcade_Grip_v2_05_Accessories_and_Docs.zip) | Parts 06, 07, 08, 09 and 11, and the paperwork | 9 MB |

Get the first one, or the five smaller ones if the big one won't download. They're ZIP files with STL files inside, and the units are millimetres. They're all on [the release page](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/tag/v0.2.0-design-alpha) too.

Put together, it's 218 mm long, 96 mm wide and about 151 mm tall. That's 20 mm longer than version 0.1.

## Before you print

- **Don't put a real phone in it.** Nothing holds it in. Use the dummy phone, part 10.
- **Print it in bright colours and keep it at home.** It's shaped like a gun. Don't carry it in public. The dark colours in our pictures are only for show.
- **Never push the dummy plug into a phone.** Part 09 is a solid lump that shows where a plug would go.
- **Start small.** Print parts 08 and 09 and check their sizes before you spend a day on the big ones. [The spec](../../../docs/spec-v0.2.md#5-print-evaluation) has more.

## What's better than version 0.1

- You can print each part in its own colour.
- The camera opening is 79 mm wide, up from 66 mm. [See the opening](views/DeepHuman_Arcade_Grip_v2_Cradle.png).
- The dummy phone has a camera bump, so it can catch a problem the old one would have hidden.
- There's room in the handle for a small circuit board, and a side panel that comes off to reach it.

## What we know is wrong with it

- We haven't printed or tested it.
- Nothing keeps the phone in.
- Nothing locks the parts together. They have tabs that line them up, and that's all.
- The trigger doesn't move, and there are no electronics.
- The camera bump on the dummy phone is a guess. We haven't measured a real one.
- The gaps between the parts are a guess too. They may be too tight or too loose on your printer.

## For the tinkerers

Run these from this folder, with Python 3.

```sh
python3 -m pip install -r requirements.txt
python3 source/build_v2.py
python3 source/check_assembly.py
```

The parts land in `stl/`. They're saved in the position they'd have when put together, so import them all at once without re-centring them and you'll see the whole grip.

GitHub built the downloads from this same code, and their fingerprints are in the first ZIP and the small parts one. The list in [`reference`](reference/SHA256SUMS.txt) is from the designer's computer, so your copies may not match it exactly. That folder also has the [shape check](reference/mesh_validation.json), which found no holes or broken faces, and the [overlap check](reference/assembly_check.json), which looks at sample points and found no parts running into each other. Neither one tells you if it'll print well or fit.

[How the pictures were made](source/README.md) and [the full spec](../../../docs/spec-v0.2.md).

Licence: [CC BY 4.0](../../../LICENSE.md).
