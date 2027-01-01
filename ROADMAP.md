# The levels

We have to clear each level before we start the next. We'll write up the ones we fail too. There are no dates, because we don't know how long any of this takes.

| Level | Version | What we're trying | How we'll know we've cleared it |
|---|---|---|---|
| 1. Draw the thing | v0.1.0 | A full-size shape you can print | **Done.** The files are out, with their problems written down. We haven't printed or tested it |
| 2. The daft keyboard test | v0.2 | Firing with a USB-C keyboard while the phone lies flat | **You are here.** An iPhone sees the keyboard, the game fires when you press a key, and aiming flat is compared with aiming the phone on its own |
| 3. Make it click | v0.3 | A USB button of our own | Test phones see it. We've recorded what happens when you press, let go, unplug and plug back in |
| 4. Our first circuit board | v0.4 | A prototype board for the trigger | The design has been reviewed, and the board works on a bench |
| 5. Put it all together | v0.5 | A grip that holds a phone, with a working trigger | It holds a dummy phone safely first. The cameras can see out, it's comfortable and it works with the games |
| Boss level | v1.0 | One you could build yourself | The instructions work for someone who isn't us, with the test results and a licence and safety check to go with them |

## Mechanical design in parallel

The [V2 design alpha](hardware/enclosure/v0.2.0/README.md) is a modular form-and-fit study. It does not clear level 2: the stock USB keyboard test and flat-phone aiming checks are still next.

## Things we haven't worked out

- **Aiming.** Does it work well enough with the phone lying flat?
- **Keeping hold of the phone.** The shape has a place for the phone to sit, but nothing stops it falling out.
- **Seeing the floor.** With the phone flat, its cameras point down, and they need a clear view.
- **Staying charged.** The trigger uses the phone's only port.
- **Fitting your iPhone.** So far it's drawn around one model, without a case. Which others should it fit?
- **Comfort.** We don't know yet. We haven't held one.

Got an answer to any of these? [Open an issue](https://github.com/DeepHuman-Studio/deephuman-arcade-grip/issues).
