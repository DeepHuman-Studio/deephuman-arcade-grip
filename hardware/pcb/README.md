# PCB — research requirements

**Status: not designed or validated.** No schematic, PCB layout, Gerbers or electronics prototype currently exists.

Purpose: a low-power arcade game input peripheral. The phone retains all sensing, game logic and communication with Apple TV. Start bench research with an ordinary compliant USB input peripheral before committing to electronics.

## Candidate requirements

- Wired USB game input recognized on target iOS versions; explore standard keyboard/HID input first.
- Predictable press/release behavior and no duplicate events on a single intended input.
- Support device connection/disconnection and existing touchscreen fallback.
- Assess USB power limits and behavior. Charging passthrough is out of v0.1 scope.
- Validate mechanical access and electrical safety before integrations.
- Retain a clearly recognizable gaming-accessory appearance.

## Deliverables once validated

Requirements, versioned KiCad project, readable schematic, manufacturing files, component list, bench test records and limitations; all reviewed before publication as a new release. No claim of Apple compatibility or certification until evidence supports it.

Hardware licence for future original electronics design source: CERN-OHL-P-2.0. See LICENSE.md.
