# Version 2: the spec

This is the detailed one. For the short version, read [the version 2 page](../hardware/enclosure/v0.2.0/README.md).

**Revision:** v0.2.0 design alpha · 1 January 2027  
**Project:** [DeepHuman Arcade Grip](https://github.com/DeepHuman-Studio/deephuman-arcade-grip)  
**Status:** Digital form/fit study; unprinted and untested. Not a functioning controller.

## 1. Design review

The approved graphite/teal and orange concept is the industrial-design reference. It shows a phone lying almost flush above a rounded, broad enclosure; a sloped grip with dark grip texture; orange nose and tactile arcade input; and a short rear USB-C connection. Version 0.1 was a monolithic silhouette study. V2 splits the form into independent parts so the shape, colour, accessibility and internal packaging can be explored before any electronics or secure attachment design.

| Concept element | V2 interpretation |
|---|---|
| Low-profile phone on top | Rounded tray, a flat nominal 166.0 × 80.8 mm well for an uncased reference iPhone |
| Dark teal chassis | Separate upper cradle and lower structural form, with visible seam and alignment keys |
| Bright orange tip | Separate, open-backed bumper with two dry-fit locating tabs |
| Angled textured handle | Separate grip core and two ribbed inlays; left side exposes an electronics study cavity |
| Physical orange input | Independent fixed cosmetic arcade input cap (no motion, switch or linkage) |
| Rear USB-C | Separate removable dock insert and blunt connector envelope; no electrical plug, contact or port-loading mechanism |
| Phone camera | Wide through-window and dummy phone with a deliberately conservative assumed camera bump |
| Future PCB | Separate generic board-size gauge; no electronic components, mounting or wiring design |

The geometry is an original parametric approximation of the render rather than a reconstruction of a known CAD file. Actual enclosure proportions, grip surface curves, finish and texture are simplified. Renders included here are from the actual exported meshes, not a photorealistic design claim.

## 2. Architecture and nominal dimensions

- Common coordinate system: +X points toward the orange front, +Z toward the phone display, Y across the body. The lowest grip vertex lies slightly below Z=0; use slicer auto-drop for individual parts. Do not separately re-centre the files if importing as an assembly.
- Overall housing envelope (including dock mock, excluding dummy phone and PCB gauge): approximately 218.0 × 96.0 × 150.86 mm.
- Nominal phone body: 163.4 × 78.0 × 8.75 mm, based on the [iPhone 17 Pro Max specifications](https://support.apple.com/en-ie/125091). The case, buttons, corner curvature, USB connector/port and camera assembly are **not measured**.
- Tray pocket: 166.0 × 80.8 mm nominal; clearance approximately 1.3 mm at each short edge and 1.4 mm each long side from the nominal plain body.
- Camera opening: nominal 46.8 × 79.0 mm rounded through-window, in both cradle and chassis. The assumed camera-block gauge occupies approximately 37.6 × 75.2 mm and protrudes 4.7 mm below the phone body. This is intentionally a study envelope, not a claim about actual camera dimensions or line of sight.
- Nominal seam separation 0.30 mm; locating keys and recesses modelled with 0.40 mm per-side clearance where defined. Printer/material tolerances and geometric tessellation can reduce real clearance. These keys only locate parts; they are not clips, latches or evaluated fasteners.
- Handle core cavity: nominal internal rectangular envelope around 27.6 × 27.2 × 69.6 mm in angled local coordinates, with rounded corners and a side access opening. The optional PCB-size dummy is 23.0 × 50.0 × 2.6 mm in its local coordinates. It does not represent a selected PCB or components, and cable routing and mounting remain unmodelled.

## 3. Parts inventory and assembly assessment

The files share the same assembly origin. STL has no native colours/units; import as millimetres. Suggested colours represent the approved visual direction. Use unmistakably bright gaming colours for any physical study; keep the accessory at home.

| ID | STL file | Colour | Purpose |
|---|---|---|---|
| 01 | 01_lower_chassis_v0.2.stl | Deep teal | Structural-form chassis with overhanging finger opening, tray key recesses and a top-open study void |
| 02 | 02_phone_cradle_v0.2.stl | Teal | Phone well, full camera opening, rear dock recess and four locating tabs |
| 03 | 03_grip_core_v0.2.stl | Dark teal | Separate angled grip with locating tongue, recessed sides and form-study electronics cavity |
| 04 | 04_grip_inlay_left_v0.2.stl | Graphite | Left cover/inlay for access to cavity |
| 05 | 05_grip_inlay_right_v0.2.stl | Graphite | Matching right-side inlay |
| 06 | 06_orange_nose_v0.2.stl | Bright orange | Separate open-backed nose cap |
| 07 | 07_arcade_input_cap_v0.2.stl | Bright orange | Fixed, non-operational cosmetic button paddle |
| 08 | 08_usb_dock_insert_v0.2.stl | Dark graphite | Separate dummy connector housing |
| 09 | 09_usb_plug_envelope_v0.2.stl | Gray | Blunt visual/volume gauge only; cannot mate with a real phone |
| 10 | 10_phone_fit_gauge_v0.2.stl | Gray | Nominal phone body with assumed camera-block keepout; dummy only |
| 11 | 11_electronics_envelope_v0.2.stl | Green | Optional abstract PCB space gauge; not a PCB |

The exploded view labels every file. The assembled and cradle views show the actual STL geometry. No assembly reference STL is provided because merging disconnected bodies would obscure the part boundaries; import all the STLs together with original coordinates to reproduce the assembled pose. If your CAD package re-centres each imported file, turn that option off and use the minimum coordinates recorded in mesh_validation.json. The file names identify parts, and the manifest includes exploded offsets and colours for visualization.

## 4. Proposed dry-fit order (bench-only)

1. Print and inspect the phone dummy and the small dock-envelope parts first. Confirm slicer dimensions and measure the printed reference before committing to the larger chassis.
2. Place the bare lower chassis on a bench. Assess the grip core tongue against its recess; do not force, glue or rely on it for secure support.
3. With the grip core off the chassis, evaluate the board-size dummy in the internal volume and the left/right inlays against their matching recesses. Check that the covers are accessible and remove them as needed.
4. Evaluate the upper cradle locating keys against the lower chassis, then evaluate the nose cap and its side tabs.
5. Check the orange input cap's visual position and reach only; the insert is fixed and is not a switch or mechanism.
6. Assess the dummy connector envelope and rear docking housing. The dummy connector is deliberately not a functional plug; never insert it into a phone.
7. With the chassis resting securely on the bench, drop the dummy phone into the well and inspect the camera-block clearance and alignment. The example contains no real-phone retention. Do not fit, swing, carry or use an actual phone in this study.

All interfaces are provisional. This is an inspection sequence, not a proven assembly path. Some fit interfaces may require changing the next CAD version. No screws, inserts, adhesive, mechanical latches, fastening torque, compliant clips or certified structural components are specified. The STL parts do not constitute a functioning controller.

## 5. Print evaluation

- Inspect individual meshes in the slicer, confirm millimetres, and arrange each on the build plate. Export coordinates intentionally preserve the assembly origin.
- PLA or PETG could be used for a non-operational visual study; actual material, infill, support, wall and orientation settings need to be chosen and inspected for your printer.
- Start with 09 and 08, then 10 and 11, and compare measurements before printing 01–06. Large chassis and cradle parts require careful support/layer inspection. The grip inlays are thin curved surfaces and may require supports or a revised orientation.
- The total solid geometric volume is **not** filament usage or target weight. The open cavities reduce geometric material envelope, but slicer infill/support and eventual production wall design determine actual mass and print duration. No drop or load tests have been run.
- Print bright orange or other unmistakable arcade colours, keep at home, and keep the prototype separate from any real weapon.

## 6. Digital checks completed

Each of the eleven exported binary STL meshes is a single connected, watertight component with no reported boundary/nonmanifold edges, inconsistent face winding or degenerate triangles at the actual quantized STL vertex precision. See [mesh_validation.json](../hardware/enclosure/v0.2.0/reference/mesh_validation.json). The analytic assembled-design overlap test samples intersecting bounding boxes at 0.35 mm pitch, with both signed distances below -0.10 mm as the interference criterion. It found no overlaps above that threshold; see [assembly_check.json](../hardware/enclosure/v0.2.0/reference/assembly_check.json).

These checks do **not** prove exact triangle separation, assembly motion clearance, physical fit, printability, secure retention, usability or electronics safety. The 0.30 mm seams and 0.40 mm nominal clearance have not been calibrated to a printer. Mesh tessellation is approximately 0.38–0.86 mm according to the part. Use SHA256SUMS.txt to verify archive files.

## 7. Next engineering milestone

| Research gate | Evidence needed |
|---|---|
| USB input baseline | Existing game app recognizes a stock wired keyboard or suitable game-controller input on a real iPhone; event timing, disconnect and touchscreen fallback recorded |
| Real device measurements | Caliper dimensions including camera module, case and rear connector area |
| Landscape operation | Existing aiming baseline compared with the device held flat; optical aiming/marker experiment separated from proven motion tracking results |
| Physical print and fit | Gauges first, measure seams and locating fits, evaluate form-only ergonomics, correct observed discrepancies |
| Electronics packaging | Decide microcontroller and input interface only after bench compatibility. The generic PCB gauge is a volume study. Select actual plug and cable envelope; review power/ESD requirements with electronics engineer |
| Retention and fastening | Develop and validate a secure attachment system and actual structural assembly using dummy devices; only then consider a real phone |

Keep phone-only games working without the accessory. No hardware sale, availability date, performance improvement, verified iOS support or production claim is made. Do not market the concept image as a finished controller.

## 8. Reproducibility

The editable Python procedural geometry, analytic assembly checker and STL renderer are in [source](../hardware/enclosure/v0.2.0/source/README.md). The original concept is a visual reference; the code is the design source. The V2 files constitute a new design alpha, not a replacement of the published v0.1 files.
