# Power paths and sense lines

These two groups are routed before any signal. DRC is blind to both: a power path cut to a sliver and a shunt sensed at the wrong place are electrically "connected".

## Kelvin and sense nets

A shunt, a feedback divider ground and an analog star point share a net name with a power or ground area. Any pour with that name will swallow them.

1. Take the sense track from the **inner edge** of the shunt pad, the side that faces the other pad. This is the one exception to "tracks end at the pad centre".
2. Run both sense tracks as a parallel pair to the filter at the IC, away from switch nodes.
3. Put a no-pour patch over the track and the filter pads. A solid pad connection or a plane via anywhere on the branch destroys the Kelvin tap.
4. A quiet ground island of the measuring IC may hang on one sense side, if the data sheet draws it so. It meets the power copper at one point only: the shunt pad.

**Check by script.** Cut all copper of the net at the edge of the shunt pad. Follow what still hangs on the sense resistor. If you reach the shunt pad again, the line is not Kelvin. If more than one tap starts on the pad, load current can flow through the branch.

What it costs: with 1 oz copper at 0.5 mΩ per square, one square of shared copper is a 25 % error on a 2 mΩ shunt.

## Power paths

For every power net write: source pin, sink pin, continuous current, lowest voltage. Then:

| Check | Limit |
|---|---|
| Narrowest copper on the real path, all layers, pours included | IPC-2221 or IPC-2152 width for the current; inner 0.5 oz needs about twice the outer 1 oz width |
| Voltage drop source to sink | ≤ 1 % of the lowest rail voltage (house number) |
| Current per via | ≤ table below; > 1.8 × is a fault |
| Pads ≥ 3 A, thermal pads | solid connection, no thermal relief |
| Foreign tracks crossing the area | 0 |

Current per via at 10 °C rise, 1 oz, from TI SLVA959B table 3-1: 0.2 mm 0.55 A · 0.25 mm 0.81 A · 0.3 mm 0.84 A · 0.4 mm 1.1 A. Current does not share equally: the vias nearest to the pin carry the most. Round up and add one.

**Vias of a power ground pin** (converter ground, shunt, thermal pad, surge clamp): current ÷ table, at least 2, right at the pin. "One via per pad" is for signal ground.

**Measure the path, not the area.** A big pour can hang on a 0.3 mm strip. Erode the copper of the net step by step until source and sink separate: the last width is the neck. Parallel routes make this test too strict, so confirm a hit with a DC solve (a resistor grid over the copper shapes, with via barrels between layers) before you call it an error.

## Switch nodes and hot loops

- Switch node: on the IC layer, no via, only as wide as the current needs. It is an antenna, so more copper is worse.
- Input capacitor loop closes on the IC layer without a via. Area ≤ 4 mm².
- Unbroken ground on the next layer under both.
- Feedback ground returns to the IC's ground pin, not to the nearest pour.

## Logic that DRC cannot check

Before layout, write the truth table of each logic gate, enable pin and detect line from the data sheet and compare it with the straps in the netlist. An inverted enable passes ERC and DRC.
