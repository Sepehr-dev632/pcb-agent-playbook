# Placement rules

Apply before any routing. Assembly gaps assume hand assembly; tighten or relax per project.

## Blocks

- Each circuit is one **compact, recognisable block**: a glance tells what it does. Never spread a block's parts around the board.
- Blocks keep a gap between them (we used ≥ 3–6 mm) and from fixed keep-outs.
- Order blocks along the power flow: input → protection → charger → storage → regulators → loads. A rail should not cross the board twice.
- Keep noisy blocks (switchers, class-D outputs, LED drivers) away from sensitive ones (mics, analog references, the antenna). Measure the distance; make it a KPI.

## Decoupling and hot loops

- Decoupling cap at the pin it serves (≤ 2 mm pad-to-pad), same layer, GND pad toward the return via or plane.
- Hot loop of each switcher (input cap – switch – GND return) as small as the datasheet layout; measure the loop **area** (target ≤ 4 mm², bad ≥ 12 mm²).
- Copy the vendor EVM / datasheet layout for power and audio chips. Never invent one.
- Exposed thermal pads get the datasheet via pattern.
- Leave room for power copper and its vias between the blocks while you place. Copper squeezed in later becomes a neck.
- Shunt and its filter parts sit next to the measuring IC, so the sense pair stays short.

## Hand-assembly gaps

| Pair | Min gap (body to body) |
|---|---|
| small passive – small passive | 0.5 mm |
| any part – tall part (inductor, switch, polymer cap, connector) | 1.0 mm |
| resistor – resistor courtyard touch | acceptable |
| any pair including a capacitor | real gap required (caps bridge and tombstone more) |

Measure on the real body from the datasheet or 3D model, not on the pad hull. Keep tall parts out of the screwdriver path around mounting holes.

## Sides and heights

- Decide which side faces the enclosure lid and set a height limit for it (we allowed only ≤ 0603 passives and low-profile ICs on that side).
- 0805 and larger, fuses, inductors, polymer caps go on the other side.
- For commercial small boards: single-sided assembly, bottom empty.

## Rows and alignment

- Same-function parts (pull-ups, LED resistors, decoupling of one IC) in one row: same rotation, same pitch, same side.
- Parts clustered toward the centre of small boards; corners empty.
- Connectors and mechanical parts on standard angles (multiples of 30/45/90°) and symmetric.
- Nothing ever outside the board outline (not even DNP parts).

## Fixed and locked parts

- Parts set by the enclosure (MCU module, LEDs, mics, switches, connectors, screws) are locked. The agent never moves them.
- Keep-out zones (antenna, module, screw columns, cable openings) are drawn as real keep-out objects so scripts can test them.
- Leave free space in front of fine-pitch connectors for fan-out (we used 10–15 mm).

## Silkscreen

- Fab minimum text height and width (common: 1.0 mm / 0.15 mm).
- Text only where it helps assembly and test: test points, wire pads, connector pin 1, multi-pin header pin numbers in assembly order.
- Short net names as labels (`3V3`, `SDA`), not designators, on dense boards.
- Labels never overlap another footprint's pads or courtyard.

## Test points

- Power rails, the I²C bus, and one large GND point. Skip test points nobody will probe.
- Test-point via concentric with its pad.
- Grouped test points get one silk frame; single ones a circle.

## Wire pads

- Wire pads on the outer side, oriented toward the wire exit, grouped in wire order, ≥ 1 mm from foreign copper.
