# Ground method

An agent left alone treats GND like any other net: it routes GND tracks, drops a via next to every pad, and the pour then lands on a board full of holes. The result is a fragmented plane and a via carpet.

The opposite mistake is as bad: applying "no GND tracks, one via per pad" to **every** pad. That cost us a wrong current measurement and converter grounds hanging on one small via.

## Three kinds of ground pads

| Kind | Examples | Connection |
|---|---|---|
| Sense ground | shunt sense side, feedback divider, analog star | own track, routed **first**, kept out of the pour |
| Power ground | converter and power-stage pins, shunt, thermal pad, surge clamp, input capacitors | solid pour plus vias by current, at least 2 → [power-and-sense](power-and-sense.md) |
| Signal ground | logic pins, pull-downs, decoupling of small ICs | pour; one via only if still floating |

## The method

1. Route sense grounds, then power copper.
2. Remove the ground pours, so the router does not run around old copper. **No other GND tracks and no GND vias while routing.**
3. Route every other net, shortest path (detour ≤ 1.6×), changing layer instead of snaking.
4. Never split another net's area with a track while a free layer exists.
5. When everything is connected, pour all layers.
6. Signal-ground pads that are still open get one via (stub ≤ 0.5 mm). Power-ground pads get their number by current.
7. Add a ground via within 1 mm of each layer change of a fast net.
8. Stitch only with a reason: high-current return, RF and antenna edges, board edge if EMC needs it.
9. Teardrops last. Added earlier, they get in the way of every later move.

## The plane layer

In a normal 4-layer stack (signal / ground / power / signal) layer 2 is the return path of everything on layer 1. Keep signals out of it; use layer 3 first. If one must cross, keep it short and away from fast nets, switch nodes and the radio.

Watch the pour clearance on the plane: raising it by 0.1 mm around vias can merge the holes into slots and cut the plane.

## Gates

| Check | Pass |
|---|---|
| GND net | one copper piece through all layers and vias |
| Plane layer alone | one piece; report every other piece above 1 mm² |
| Outer-layer pour | may be in pieces; every piece has a pad or a via |
| GND tracks | 0, except listed sense nets and pad-to-via stubs ≤ 0.5 mm |
| GND vias | each has a job: pad, current, heat, return, fence |
| Fast nets crossing a gap in their reference plane | 0 |

## Return path

For every fast or noisy segment, the next layer under it must be ground over its full length. A layer change keeps its return path only with a ground via within about 1 mm. Score the share of fast-net length that is referenced; target ≥ 0.9.
