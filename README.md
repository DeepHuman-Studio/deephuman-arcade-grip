# Arcade Grip

**We've never made hardware before. This is us having a go.**

The Arcade Grip is a grip for the iPhone you play our light gun games with. The phone lies flat along the top, you look down it like a sight, and one day a real trigger will plug into its USB-C port. The 3D files are free, so you can build one too.

![Concept picture of the Arcade Grip: a dark teal and orange arcade controller with an iPhone lying flat along the top, showing the Brinehold screen](docs/images/concept.jpg)

*Concept picture. This is where we'd like to end up. The design is still changing.*

And this is where we actually are:

![Version 2 put together, drawn from its 3D files: a dark teal body with a grey dummy phone on top, an orange nose and an orange trigger](hardware/enclosure/v0.2.0/views/DeepHuman_Arcade_Grip_v2_Assembled.png)

*Version 2, straight from the 3D files, with a dummy phone on top. The trigger doesn't move and nothing holds the phone in. The colours are for show, so print yours brighter.*

Version 2 comes in eleven parts. There's a tray for the phone, a handle with room inside for electronics, a wider hole for the cameras and an orange nose. [See it pulled apart](hardware/enclosure/v0.2.0/README.md).

**New: [V2.1 – iPhone 17 family](hardware/enclosure/v0.2.1/README.md)** has a common chassis and three size-specific trays for the iPhone 17, 17 Pro and 17 Pro Max. The phone-reference meshes are not distributed. [See the V2.1 release](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/releases/tag/v0.2.1-design-alpha).

It started as [one orange lump](hardware/enclosure/v0.1.0/README.md), earlier the same day.

## Player 1, start here

| I want to… | Go to |
|---|---|
| Get the 3D files | [Version 2.1](hardware/enclosure/v0.2.1/README.md), [Version 2](hardware/enclosure/v0.2.0/README.md), or [version 0.1](hardware/enclosure/v0.1.0/README.md) if you like the lump |
| Read the story so far, wrong turns included | [The timeline](https://deephuman.studio/fun-projects/arcade-grip#timeline) |
| See what we're trying next | [The roadmap](ROADMAP.md) |
| Tell you what you got wrong | [Open an issue](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues), we'd love it |

## Read this before you print

- **Don't put a real phone in it.** Nothing holds the phone in, so it could fall out. Use the dummy phone that comes with the files.
- **Print it in a bright colour.** It's shaped like a gun, and it should look like a toy from across the room.
- **Keep it at home.** Don't carry it in public, where somebody could take it for a real one.

## What we know is wrong with version 2

- We haven't printed or tested it. A computer has checked the files, and that's all.
- Nothing keeps the phone in, and nothing locks the parts together.
- The trigger is a solid piece that doesn't move. The USB-C plug is a dummy, and there are no electronics.
- We made the camera opening wider, 79 mm instead of 66 mm, and gave the dummy phone a camera bump. We guessed the size of that bump. Nobody has measured a real one for us yet.
- The gaps between the parts are a guess too. Yours may come out tight or loose.

[Version 0.1 has its own list](hardware/enclosure/v0.1.0/README.md#what-we-know-is-wrong-with-it).

Found something else? [Add it to the list](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues).

## A thank you to Satyr

For V2.1, we're using [Satyr's brilliant iPhone 17 lineup models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) on Printables as dimensional references for the iPhone 17, 17 Pro and 17 Pro Max.

Thank you, [Satyr](https://www.printables.com/@Satyr), for creating and sharing these amazing models. They've saved us a huge amount of work.

The models are used only to study the dimensions and clearances of the grip. We rotated and positioned private copies in our CAD assembly; the finished accessory is intended to hold a real iPhone, not a 3D-printed phone. The reference models are not bundled with our open-hardware files and remain under Satyr's separate [CC BY-NC 4.0 licence](https://creativecommons.org/licenses/by-nc/4.0/). The current design is still an untested form-and-fit study, so use a dummy for prototype testing.

## Next level: plug in a keyboard

We have a new shape, but the big question hasn't changed. Before we print anything, we'll plug an ordinary USB-C keyboard into an iPhone, hold the phone flat and fire with the space bar. It'll look daft.

It costs nothing, and it gives us the answer: can you aim with the phone lying flat? If you can't, there's no grip. The [roadmap](ROADMAP.md) has the levels after that.

## What's in the box

```text
hardware/enclosure/v0.2.1/   version 2.1, three interchangeable phone cradles
hardware/enclosure/v0.2.0/   version 2, in eleven parts
hardware/enclosure/v0.1.0/   version 0.1, the first shape
docs/spec-v0.2.md            version 2 in detail
docs/spec-v0.1.md            version 0.1 in detail
docs/test-plan.md            what we've checked, and what we haven't
docs/electronics.md          what the trigger electronics will need to do
ROADMAP.md                   the levels, from first shape to boss fight
CHANGELOG.md                 what changed in each version
CONTRIBUTING.md              how to join in
LICENSE.md                   what you can do with all this
```

## Is it really free?

Yes. Our original enclosure versions are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Print them, change them, share them or sell what you make, as long as you credit DeepHuman Studio, link to the licence and say what you changed. They come as they are, with no promises. [LICENSE.md](LICENSE.md) says which licence covers what.

Only the grip is open source. Our games, our name and logo, and the technology that turns an iPhone into a light gun are not. If you'd like to use that technology, [you can license it](https://deephuman.studio/phone-gun).

## You won't need one

[Brinehold](https://deephuman.studio/brinehold), [Custard Fair](https://deephuman.studio/custard-fair) and [Drybell](https://deephuman.studio/drybell) play with just the iPhone in your hand. The grip would be an extra. It isn't for sale, and making hardware isn't one of our services. We're doing it for fun.

Made by [DeepHuman Studio](https://deephuman.studio). Printed one, or fixed something? [Show us](mailto:hello@deephuman.studio?subject=Arcade%20Grip).
