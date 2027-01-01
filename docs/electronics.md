# The trigger electronics

**There aren't any yet.** No circuit, no board and no code. This is the list of what they'd have to do.

We'll start with an ordinary USB keyboard, because somebody else has already made those work. If the phone and the game are happy with a keyboard, we'll know what our own button has to copy.

## What it needs to do

- Plug in by USB-C and be recognised by the iPhone. We'll try acting as a standard keyboard first.
- Fire once when you press once. Never twice, never not at all.
- Cope with being unplugged and plugged back in.
- Leave the buttons on the phone's screen working.
- Use little power, and be electrically safe. Charging the phone at the same time isn't part of version 0.1.
- Fit in something that still looks like an arcade toy.

The phone keeps doing the clever parts: the aiming, the game and talking to the TV.

## What we'll share when it works

The circuit drawings and board design (KiCad), the files to have one made, a parts list, the code that runs on it, our test results and what's wrong with it. We won't say it works with Apple devices, or is certified, until we can show it.

The electronics will be under CERN-OHL-P-2.0 and the code under MIT. [LICENSE.md](../LICENSE.md) has the details. Our games and phone gun technology won't be in there.
