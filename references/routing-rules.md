# Routing rules

Hard rules with a number and an automatic check each. "Hard" means a batch is not done while any of them is non-zero in the area the agent touched.

## Geometry

| # | Rule | Check |
|---|---|---|
| R1 | Tracks only 0/45/90° or arcs; no acute corners | segment angle histogram; corner angle < 90° |
| R2 | One width per route; width changes only at a pad neck-down | width changes along a path away from pads |
| R3 | Signal ≥ 0.2 mm; power sized by IPC-2221/2152 for its real current | width vs per-net current table |
| R4 | Track ends at the pad centre, entering along the pad axis or at 45°. Exception: Kelvin taps leave the inner edge of the shunt pad | end-point offset from pad centre; entry angle |
| R5 | No micro-jogs, kinks or zig-zags (< 0.3 mm segments between bends) | short segments between two bends |
| R6 | No dangling ends, stubs after vias, duplicate or overlapping tracks | graph degree-1 ends not on a pad/via; collinear overlaps |
| R12 | Tracks **end** exactly at the via centre, or on the centre line of a wide track they join. Passing through or grazing is not a joint | end-point offset ≤ 0.01 mm; net still one piece with all tracks 0.06 mm narrower |
| R13 | Different-net copper doesn't hug a pad/via at minimum clearance when there is room: keep ≥ 0.2 mm | clearance histogram 0.127–0.2 mm |

## Path length

- **Detour ratio:** routed length ≤ **1.6×** the straight pad-to-pad distance (two-pin nets) or ≤ 2.0× the pad minimum spanning tree (multi-pin). Example: pads 5 mm apart → max 8 mm.
- If a layer is blocked, **change layer** (one through via) instead of going around.
- Exempt only length-matched nets, sense pairs and nets that go around a power area or a hot loop, with the reason logged.
- Long trunks that would wander across the board go on an inner layer as short straight runs.

## Layers

- Use the inner **signal** layer first; do not crowd the outer layers while it is empty.
- The ground plane layer carries no signals ([ground-method](ground-method.md)).
- Outer layers: short pad escapes, parts, and fills.
- Keep the layer next to a differential pair (USB etc.) solid under it.
- Don't route outer-layer tracks through screw / mounting clearance circles; take them on an inner layer.

## Vias

- Every non-GND via is a necessary layer change. No `via → inner jog → via` chains, no duplicates.
- Through via L1 ↔ L4 is one via, not two.
- Vias placed neat: rows/columns on a grid, equal pitch, aligned with nearby tracks.
- Check annular ring against the fab: with a 0.127 mm minimum ring, 0.2/0.4 mm vias fail; use 0.3/0.6 or 0.2/0.45+.
- Before you delete a via as "redundant", check what ended on it. Afterwards the old track ends must reach the remaining copper to its centre line.
- Every layer change of a fast net gets a ground via within 1 mm.
- Via-in-pad only where the fab supports it (filled/capped) or for thermal pads with a defined via pattern.

## Power and fills

Widths, vias and the path check are in [power-and-sense](power-and-sense.md). Power copper is drawn **before** signals.

- High-current nets as **fills**, not wide tracks. Switch nodes: as small as the current allows.
- Fill outlines: straight edges at 0/45/90° or arcs concentric with the board. No blobby or crooked outlines.
- One fill per connection; no stacked fills of one net.
- No slivers or necks < 0.25 mm.
- Decoupling caps of a fill-fed rail sit on the fill; the feed from fill to load is straight (≤ 1.3×, ≤ 2 bends).
- Never cut a power fill with another net's track.

## Clearances and holes

- Round clearances around holes and screws (arcs, not octagons).
- Copper-to-edge ≥ the fab value plus margin; slots and mouse-bite tabs included.

## Hygiene sweep (whole board, by script)

Run after every batch, on the whole board, not just where the human pointed:

- dangling / stub tracks
- vias not tied to same-net copper on both layers
- pointless GND vias or GND tracks
- wide-track round end-caps bulging past a pad
- wide power tracks running over other parts' bodies
- pour slivers and thin necks on high-current paths

Finish with a **current-flow map**: tracks, zones and fills of each power net colour-coded by width vs required width, necks marked.
