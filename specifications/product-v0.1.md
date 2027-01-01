# DeepHuman Arcade Grip
## Product concept & prototype specification
**Version:** 0.1 · **Date:** 1 January 2027 · **Status:** Concept / form-and-fit prototype

## 1. Product vision

Bring the physical experience of an arcade controller to DeepHuman's phone-based games without requiring a dedicated tracking system in the accessory. A player's own phone lies horizontally in a low-profile dock, with its display facing up. A comfortable grip and a large, tactile game input button give the physical form of an arcade controller. The phone remains the computing, sensing and communications device; the existing phone-only experience remains available.

Initial target games: Brinehold, Custard Fair and Drybell. Accessory integration has not yet been implemented or verified in any of them.

## 2. Industrial design

- Graphite/teal rounded enclosure; highly visible orange nose and input paddle; clearly identifiable as a game accessory, not a realistic firearm.
- Flat, landscape phone cradle, screen exposed; open underside camera region to avoid obscuring the phone's optical sensors.
- Sculpted grip and generous finger opening; no operating trigger or electronics in the first physical mockup.
- Rear access notch to evaluate a future USB-C connection.
- Optional accessory, not a prerequisite for playing the games.

The concept render is a visual direction, not a CAD drawing. The STL was generated with AI assistance using procedural mesh code and approximates the silhouette, grip and phone layout. Surface details, colour, connector, phone securing mechanism and electronics shown in the render are not modeled as functional components.

## 3. Initial geometry and compatibility

| Item | v0.1 nominal value |
|---|---|
| Reference phone | iPhone 17 Pro Max, uncased |
| Reference phone body | 163.4 × 78.0 × 8.75 mm |
| Reference phone mass | 231 g |
| Phone pocket internal envelope | 165.4 × 80.0 mm, nominal |
| Clearance | 1.0 mm per side nominal; verify with calibration print |
| Printed mockup bounding dimensions | 198.0 × 92.0 × 132.69 mm (length × width × height) |
| Approximate tessellation sampling | 1.15 mm nominal for both meshes |
| CAD units | Millimetres; STL itself is unitless |
| Parts | One-piece grip form, separate nominal phone fit gauge |
| Material | PLA or PETG for an initial static evaluation; no material certification |
| Production mass | TBD after a hollow enclosure and retention concept are developed |

Reference: [Apple iPhone 17 Pro Max technical specifications](https://support.apple.com/en-ie/125091). The fit gauge excludes camera protrusions, display lip, precise corner geometry, buttons and cases. The device-size assumptions are not a dimensional drawing from Apple. Neither fit nor sensor clearance has been physically validated.

## 4. Proposed system architecture

- **Phone:** Existing DeepHuman motion sensing, aiming, calibration, display, game communications and haptics.
- **Grip:** Future removable phone retention and wired digital game-input interface. Explore a standard USB game-controller/HID approach; validate recognition and input handling on the exact iOS versions and devices first.
- **Apple TV:** Existing game runtime, rendering and game state.
- **Connection:** Existing phone-to-TV game link; grip-to-phone wired USB-C is a proposed separate input path.
- **Scope:** No additional tracking camera, wireless link or power source is assumed in this prototype. The interface, firmware, electrical design, power behavior and compatibility remain research items.

Treat the normal touchscreen input as a fallback. Do not promise universal compatibility, lower latency or hardware-assisted accuracy before comparative tests.

## 5. What to print first

1. Load both STL files into your slicer in millimetres. Check the envelopes against the table.
2. Print the fit gauge first with modest infill. Measure it with calipers; the gauge is intentionally simplified.
3. Preview the grip mesh through the slicer's layer view. Choose the supported orientation and infill suited to the printer; supports will be required for some overhangs.
4. Insert only the dummy gauge to evaluate the cradle and ergonomic form. Do not use the printed mockup to secure or swing a real phone: there is no retention mechanism, structural or drop testing.
5. Check comfort, finger reach, front/rear visibility and body balance. Mark issues against the render and record actual print dimensions.

The geometry is a closed solid volume, not a hollow production shell. Slicer infill and supports determine actual filament use and print time. Enclosure mass, part strength, securing, assembly and dropped-device behavior are not validated.

## 6. Mesh validation

Both binary STL meshes were generated as single connected components, with zero boundary edges, zero non-manifold edges, zero inconsistent winding edges and zero degenerate triangles in generator validation. See mesh_validation.json. Watertightness is a topology check, not a guarantee of ergonomics, printability, a production-ready part, or safe phone retention.

## 7. Development and acceptance plan

| Stage | Acceptance evidence |
|---|---|
| P0 – Form | Fit gauge dimensional check; agree silhouette and hand comfort; inspect layer preview |
| P1 – Phone fit | Physical device measurements, cases decision, optical clearance and secure retention demonstrated with dummy device |
| P2 – Input research | On a bench, confirm USB-C game input recognition on target iOS devices; one intended button event per press; fallback behavior |
| P3 – Game integration | Verify the input in all three games, reconnect behavior, calibration and UI accessibility |
| P4 – Performance | Record motion-to-screen and button-to-screen latency, frame rates, missed or duplicate inputs and session stability; compare with phone-only baseline |
| P5 – Product engineering | Design lightweight enclosure, validate materials, retention, reliability and regulatory requirements; review age suitability and consumer instructions |

## 8. Status and website positioning

**Working project name:** DeepHuman Arcade Grip

**Coming soon / in development** — no price, release date, order facility or compatibility certification. The product render should be labeled as a concept. This is an optional hardware concept for the existing DeepHuman phone-light-gun technology, not needed to play the games. Invite interest and feedback rather than take pre-orders.

**Suggested public copy:**

> Your phone. A proper arcade feel.
>
> We're exploring a physical controller for our phone-based arcade games. Lay your iPhone flat in the grip, with the screen still visible. The idea is a tactile game input connected over USB-C while the phone handles aiming and the connection to Apple TV.
>
> Designed with Brinehold, Custard Fair and Drybell in mind. The current design is a concept and a printable form study; electronics, fit and game integration still need testing. You won't need one to play our games.

## 9. Prototype package

- Arcade_Grip_Concept_v0.1.stl – printable, inert ergonomic form study.
- iPhone_17_Pro_Max_Fit_Gauge.stl – simplified nominal dummy phone.
- arcade-grip-render.jpg – original product visualization, not an STL render.
- generate_arcade_grip.py – editable procedural mesh source (Python + NumPy).
- mesh_validation.json – generator validation record.
- DeepHuman_Arcade_Grip_Spec.md – this document.

