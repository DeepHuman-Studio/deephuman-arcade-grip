# Arcade Grip

**We've never made hardware before. This is us having a go.**

The Arcade Grip is a grip for the iPhone you play our light gun games with. The phone lies flat along the top, you look down it like a sight, and one day a real trigger will plug into its USB-C port. The 3D files are free, so you can build one too.

![Concept picture of the Arcade Grip: a dark teal and orange arcade controller with an iPhone lying flat along the top, showing the Brinehold screen](docs/images/concept.jpg)

*Concept picture. This is where we'd like to end up. The design is still changing.*

And this is where we actually are:

![Version 2.2 in three sizes, for the iPhone 17, 17 Pro and 17 Pro Max. Each has an empty phone tray with a camera opening of a different size](hardware/enclosure/v0.2.2/views/V2.2_Cradle_Comparison.png)

*Version 2.2, straight from the 3D files. The trigger doesn't move and nothing holds the phone in. The colours are for show, so print yours brighter.*

It now comes in three sizes, for the iPhone 17, 17 Pro and 17 Pro Max. The body, handle and nose are the same for all three. You only swap the tray the phone sits in. [See version 2.2](hardware/enclosure/v0.2.2/README.md), or [see what's inside it](hardware/enclosure/v0.2.0/README.md).

It started on 1 January as [one orange lump](hardware/enclosure/v0.1.0/README.md).

## Coming next: version 3

![Version 3.2 preview: an orange and aqua controller with a dark textured grip, and four small pads holding a plain block where the phone goes](hardware/enclosure/v3-2-preview/views/studio.jpg)

*Look, don't print. This is a picture of the new 3D model, and there are no files for it yet.*

Version 2.2 looked boxy next to our concept picture, so we've sculpted [a new outside](hardware/enclosure/v3-preview/README.md). Version 3.2 shows how it could come apart and how the phone goes in. [Have a look at version 3.2](hardware/enclosure/v3-2-preview/README.md).

## Player 1, start here

| I want to… | Go to |
|---|---|
| Get the 3D files | [Version 2.2](hardware/enclosure/v0.2.2/README.md), the newest. The older ones are still here: [2.1](hardware/enclosure/v0.2.1/README.md), [2](hardware/enclosure/v0.2.0/README.md) and [0.1](hardware/enclosure/v0.1.0/README.md) |
| See what's coming | [Version 3.2](hardware/enclosure/v3-2-preview/README.md), in pictures only. [Version 3](hardware/enclosure/v3-preview/README.md) came first |
| Read the story so far, wrong turns included | [The timeline](https://deephuman.studio/fun-projects/arcade-grip#timeline) |
| See what we're trying next | [The roadmap](ROADMAP.md) |
| Tell you what you got wrong | [Open an issue](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues), we'd love it |

## Read this before you print

- **Don't put a real phone in it.** Nothing holds the phone in, so it could fall out. Use a dummy phone.
- **Print it in a bright colour.** It's shaped like a gun, and it should look like a toy from across the room.
- **Keep it at home.** Don't carry it in public, where somebody could take it for a real one.

## What we know is wrong with version 2.2

- We haven't printed or tested it. A computer has checked the files, and that's all.
- Nothing keeps the phone in, and nothing locks the parts together.
- The trigger is a solid piece that doesn't move. The USB-C plug is a dummy, and there are no electronics.
- The finger loop is whole again, but it's smaller than it was. We don't know if it's strong or comfortable.
- The phone sizes come from 3D models, not from real iPhones we've measured.
- The cameras can see straight out now, but the grip still hides the edges of a wide view. We don't know how much that matters in a game.
- We don't know if you can reach the phone's side buttons.
- The gaps between the parts are a guess. Yours may come out tight or loose.
- It doesn't come with a dummy phone. [Here's where to find one](hardware/enclosure/v0.2.2/README.md#you-need-a-dummy-phone).

The older ones have their own lists: [version 2.1](hardware/enclosure/v0.2.1/README.md#what-we-know-is-wrong-with-it), [version 2](hardware/enclosure/v0.2.0/README.md#what-we-know-is-wrong-with-it) and [version 0.1](hardware/enclosure/v0.1.0/README.md#what-we-know-is-wrong-with-it).

Found something else? [Add it to the list](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues).

## A thank you to Satyr

To get the phone sizes right, we used [Satyr's brilliant iPhone 17 models](https://www.printables.com/model/1411439-iphone-17-lineup-17-17-pro-17-pro-max/files) on Printables.

Thank you, [Satyr](https://www.printables.com/@Satyr), for making and sharing them. They've saved us a huge amount of work.

We only used them to work out sizes and gaps. They aren't in our downloads, and they have their own licence, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), which doesn't allow commercial use.

## Next level: plug in a keyboard

We have a new shape, but the big question hasn't changed. Before we print anything, we'll plug an ordinary USB-C keyboard into an iPhone, hold the phone flat and fire with the space bar. It'll look daft.

It costs nothing, and it gives us the answer: can you aim with the phone lying flat? If you can't, there's no grip. The [roadmap](ROADMAP.md) has the levels after that.

## What's in the box

```text
hardware/enclosure/v3-2-preview/   pictures of version 3.2, nothing to print yet
hardware/enclosure/v3-preview/   pictures of version 3, nothing to print yet
hardware/enclosure/v0.2.2/   version 2.2, with the finger loop fixed
hardware/enclosure/v0.2.1/   version 2.1, in three iPhone sizes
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

Yes. Every version of the grip is shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Print them, change them, share them or sell what you make, as long as you credit DeepHuman Studio, link to the licence and say what you changed. They come as they are, with no promises. [LICENSE.md](LICENSE.md) says which licence covers what.

Only the grip is open source. Our games, our name and logo, and the technology that turns an iPhone into a light gun are not. If you'd like to use that technology, [you can license it](https://deephuman.studio/phone-gun).

## You won't need one

[Brinehold](https://deephuman.studio/brinehold), [Custard Fair](https://deephuman.studio/custard-fair) and [Drybell](https://deephuman.studio/drybell) play with just the iPhone in your hand. The grip would be an extra. It isn't for sale, and making hardware isn't one of our services. We're doing it for fun.

Made by [DeepHuman Studio](https://deephuman.studio). Printed one, or fixed something? [Show us](mailto:hello@deephuman.studio?subject=Arcade%20Grip).
