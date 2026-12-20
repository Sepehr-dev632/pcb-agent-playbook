# Ground method

The most repeated instruction in the whole project. An agent left alone treats GND like any other net: it routes GND tracks, drops a GND via next to every pad, and then the pour arrives on top of a board already full of holes. The result is fragmented planes and a via carpet.

## The method

1. **During routing there are no GND tracks and no GND vias.** Remove all pours on all layers so the router doesn't route around old copper.
2. **Route every other net first,** shortest path (detour ≤ 1.6×), changing layer instead of snaking.
3. **Never split another net's fill** with a track while a free layer exists. (We had a track cut an inner-layer fill, then patched with vias and a jumper, while the next inner layer was empty.)
4. **Only after every other net is connected:** pour all layers.
5. **Then add one GND via** (stub ≤ 0.5 mm) only where an outer-layer GND pad is still unconnected.
6. **Stitching vias only where they earn their place:** high-current return paths, around RF / antenna edges, along board edges at λ/20 spacing if EMC needs it.
7. **Analog ground** that must stay a star net stays a tracked star, not a pour.
8. **Teardrops are the very last step,** after the final pour and the GND fix-up vias. Teardrops added earlier get in the way of later track moves and re-pours, and the next edit has to remove them again.

## Gates

| Check | Pass |
|---|---|
| GND layer pieces | 1 per layer (no islands) |
| GND tracks | 0 except the defined star nets and short pad-to-via stubs |
| GND vias without a reason | 0 (each one ties a pad, stitches a high-current path, or fences RF) |
| Signal crossing a split in its reference plane | 0 for fast nets |

## Return path check (what the KPI measures)

For every fast or noisy signal segment, check that the adjacent layer under it is GND copper over its full length. A **layer change** keeps its return path only if a GND via sits within ~1 mm of the signal via. Count the fraction of fast-signal length that is referenced. Target ≥ 0.9.

