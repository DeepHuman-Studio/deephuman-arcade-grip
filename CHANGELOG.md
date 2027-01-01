# What changed

Newest first. Old versions stay up, mistakes and all.

## v0.2.0-design-alpha, 1 January 2027: eleven separate parts

- Separate cradle, chassis, grip and inlays, orange nose, cosmetic input cap, dummy USB-C dock and connector envelope, phone and PCB size gauges.
- Wider nominal 79 mm camera opening, with a conservative assumed bump on the dummy phone.
- Editable design, an actual-mesh exploded view and digital topology and sampled assembly-check records.
- Reproducible STL build and release packaging.

**What it can't do:** the input cap is fixed, the connector is a dummy, there is no secure retention, and we haven't printed or tested the design. This mechanical alpha does not clear the keyboard experiment or demonstrate flat-phone aiming.

[Review V2](hardware/enclosure/v0.2.0/README.md).

## v0.1.0, 1 January 2027: the first shape

- The first 3D design: a full-size grip in one piece, and a dummy iPhone 17 Pro Max to try the fit.
- The code that makes the shape, created with AI assistance, and the results of its own checks on the files.
- A script that downloads the original 3D files and makes sure they're the right ones.
- The spec, the test plan and the roadmap.

**What it can't do:** there's no working trigger, no electronics and nothing to hold a phone. It hasn't been printed or tested with a phone or a game.

**Problem we found after making it:** the camera opening is 66 mm wide, which may be too narrow for the bump around the iPhone 17 Pro Max's cameras. The dummy phone has no bump, so it won't show you the problem.

[Get the files](hardware/enclosure/v0.1.0/README.md)
