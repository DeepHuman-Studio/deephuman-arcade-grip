# Arcade Grip

**We've never made hardware before. This is us having a go.**

The Arcade Grip is a grip for the iPhone you play our light gun games with. The phone lies flat along the top, you look down it like a sight, and one day a real trigger will plug into its USB-C port. The 3D files are free, so you can build one too.

![Concept picture of the Arcade Grip: a dark teal and orange arcade controller with an iPhone lying flat along the top, showing the Brinehold screen](docs/images/concept.jpg)

*Concept picture. This is where we'd like to end up. The design is still changing.*

## V2: the next shape

![V2 assembled form, rendered from the actual STL meshes](hardware/enclosure/v0.2.0/views/DeepHuman_Arcade_Grip_v2_Assembled.png)

*V2 design alpha, straight from the meshes. It still has no working trigger or phone retention.*

We've split the design into eleven parts, widened the camera opening to a nominal 79 mm, added a dummy camera bump, a removable connector insert and a space gauge for future electronics. The digital checks passed, but nothing has been physically printed or tested. [See the exploded view, source and files](hardware/enclosure/v0.2.0/README.md).

And this is where we started:

![Version 0.1 from two sides: a plain orange handle with a flat tray for the phone on top and a square opening for its cameras](docs/images/v0.1.webp)

*Version 0.1, straight from the 3D file. No screws, no trigger that moves and nothing to keep the phone in.*

## Player 1, start here

| I want to… | Go to |
|---|---|
| Get the 3D files | [V2 design alpha](hardware/enclosure/v0.2.0/README.md) · [Version 0.1](hardware/enclosure/v0.1.0/README.md) |
| Read the story so far, wrong turns included | [The timeline](https://deephuman.studio/fun-projects/arcade-grip#timeline) |
| See what we're trying next | [The roadmap](ROADMAP.md) |
| Tell you what you got wrong | [Open an issue](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues), we'd love it |

## Read this before you print

- **Don't put a real phone in it.** Nothing holds the phone in, so it could fall out. Use the dummy phone that comes with the files.
- **Print it in a bright colour.** It's shaped like a gun, and it should look like a toy from across the room.
- **Keep it at home.** Don't carry it in public, where somebody could take it for a real one.

## What we know is wrong with version 0.1

- We haven't printed or tested it.
- Nothing keeps the phone in.
- The camera opening is 66 mm wide. That may be too narrow for the bump around the iPhone 17 Pro Max's cameras, and then the phone wouldn't lie flat.
- The dummy phone has no camera bump, so it can fit when a real phone doesn't.
- The trigger is a solid lump. It doesn't move, and there are no electronics yet.

Found something else? [Add it to the list](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues).

## Next level: plug in a keyboard

Before we print anything, we'll plug an ordinary USB-C keyboard into an iPhone, hold the phone flat and fire with the space bar. It'll look daft.

It costs nothing, and it answers the big question: can you aim with the phone lying flat? If you can't, there's no grip. The [roadmap](ROADMAP.md) has the levels after that.

## What's in the box

```text
hardware/enclosure/v0.1.0/   the first shape and its source
hardware/enclosure/v0.2.0/   the eleven-part mechanical design alpha
docs/spec-v0.2.md            V2 sizes, assembly study and limitations
docs/spec-v0.1.md            sizes, ideas and open questions
docs/test-plan.md            what we've checked, and what we haven't
docs/electronics.md          what the trigger electronics will need to do
ROADMAP.md                   the levels, from first shape to boss fight
CHANGELOG.md                 what changed in each version
CONTRIBUTING.md              how to join in
LICENSE.md                   what you can do with all this
```

## Is it really free?

Yes. Version 0.1 is shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Print it, change it, share it or sell what you make, as long as you credit DeepHuman Studio, link to the licence and say what you changed. It comes as it is, with no promises. [LICENSE.md](LICENSE.md) says which licence covers what.

Only the grip is open source. Our games, our name and logo, and the technology that turns an iPhone into a light gun are not. If you'd like to use that technology, [you can license it](https://deephuman.studio/phone-gun).

## You won't need one

[Brinehold](https://deephuman.studio/brinehold), [Custard Fair](https://deephuman.studio/custard-fair) and [Drybell](https://deephuman.studio/drybell) play with just the iPhone in your hand. The grip would be an extra. It isn't for sale, and making hardware isn't one of our services. We're doing it for fun.

Made by [DeepHuman Studio](https://deephuman.studio). Printed one, or fixed something? [Show us](mailto:hello@deephuman.studio?subject=Arcade%20Grip).
