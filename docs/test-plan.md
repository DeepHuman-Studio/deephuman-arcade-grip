# What we've tested

Not much yet. A computer has checked the 3D files for every version. We haven't printed them, put a phone in one, dropped one or played a game with one.

| Test | What we're checking | Where we are |
|---|---|---|
| CAD-01 | The files are the originals | **Passed** for version 0.1, which matches [SHA256SUMS](../hardware/enclosure/v0.1.0/SHA256SUMS), and for versions 2 and 2.1, which match the lists inside their downloads |
| CAD-02 | The shapes have no holes or broken faces | **Passed.** See the results for [version 0.1](../hardware/enclosure/v0.1.0/mesh_validation.json) and [version 2](../hardware/enclosure/v0.2.0/reference/mesh_validation.json). Versions 2.1 and 2.2 have theirs inside their downloads |
| CAD-03 | The parts don't run into each other | **Passed on screen,** by checking sample points. See [version 2's result](../hardware/enclosure/v0.2.0/reference/assembly_check.json). It doesn't prove the printed parts will fit |
| CAD-04 | 3D models of the three iPhones fit in versions 2.1 and 2.2 | **Passed on screen,** by checking sample points. See [version 2.2's result](../hardware/enclosure/v0.2.2/validation/local_fit_summary.json). Real phones may differ |
| CAD-05 | The finger loop is whole, and nothing blocks the camera opening | **Passed on screen** for version 2.2. Version 2.1 failed both. See [the result](../hardware/enclosure/v0.2.2/validation/local_clearance_summary.json). The edges of a wide camera view are still hidden |
| PRINT-01 | The dummy phone prints at the right size, and the grip's supports look sensible | Not done |
| FIT-01 | A phone fits and its cameras can see out. Needs a real camera bump measured and a dummy with a bump. No real phone until something holds it in | Not done |
| INPUT-01 | An iPhone sees an ordinary USB-C keyboard | Not done. **This one's next** |
| INPUT-02 | One press fires once, and it copes with being unplugged. The screen buttons still work | Not done |
| TRACK-01 | Aiming with the phone flat, compared with the phone on its own | Not done. **This one's next** |
| PERF-01 | The delay between pressing the trigger and seeing the shot | Not done |
| SAFE-01 | The grip holds on to a phone and doesn't break. Dummy phone first | Not done |

## Writing up a test

Put down the date, the phone and iOS version, the game version, where you were, how many times you tried, what you measured and what went wrong. Leave out anything personal. Nothing gets marked as passed until we can show why.

## Check the files yourself

The pages for [version 2.2](../hardware/enclosure/v0.2.2/README.md#for-the-tinkerers), [version 2.1](../hardware/enclosure/v0.2.1/README.md#for-the-tinkerers), [version 2](../hardware/enclosure/v0.2.0/README.md#for-the-tinkerers) and [version 0.1](../hardware/enclosure/v0.1.0/README.md#for-the-tinkerers) have the commands. They check the files, not whether the grip is any good.
