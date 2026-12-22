# KPI scoring — the agent's objective function

Use a number, not your eye. Build a script that reads the board dump (+ DRC result + ratsnest + pour result) and returns a 0–100 score with a per-KPI breakdown and coordinates of every defect. Run it before and after every batch.

## Scoring rules

- Each KPI scores 0–10, linear between a **good** and a **bad** threshold.
- Total = weighted mean, out of 100.
- **Gates:** DRC errors and unrouted connections. If either fails, cap the total at 60.
- Bands: ≥ 90 ready to order · 80–89 minor fixes · 70–79 serious fixes · < 70 weak.
- Every KPI stores: good, bad, weight, unit, source (standard / datasheet / human rule).
- **No measurement = failed.** An empty list must never score as "no defects". Print how many objects each KPI looked at.

## Blind spots we paid for

Our score stood at 85 of 100 while an outside review still found real faults. Test your own script against each line:

| Blind spot | What it hid |
|---|---|
| poured copper loaded without net names | the narrowest place of a battery path |
| only outer layers scanned for necks | the same path, on an inner layer |
| empty result scored as the best value | a whole group with full marks |
| the human's own copper exempt from **all** checks | a joint that held by 0.06 mm. Exempt it from look rules only |
| sub-boards filtered out | everything on them |
| fewer vias = more points | thermal and power vias became "defects" |
| no row for sense nets | a shunt that was not Kelvin |

To prove a new check, run it on an old state that has the fault and on the repaired one. It must fail the first and pass the second.

## Groups (example weights)

| Group | Weight | KPIs |
|---|---|---|
| A Manufacturability | 12 + 2 gates | DRC, unrouted, via annular ring, copper-to-edge, clearance margin to 0.2 mm, tracks < min width |
| B Current capacity | 16 | voltage drop and neck per power path, current per via, GND return necks. Give it as much weight as the look rows |
| C Copper hygiene | 14 | dangling ends, one-sided vias, stray GND tracks, pour slivers, bulging end-caps, acute angles, power track over part bodies |
| D EMC & return path | 21 | % of fast-signal length over GND, hot-loop area, decoupling distance, noisy↔sensitive adjacency, GND coverage, bus length skew |
| E Mechanical | 10 | screw circles, mic/acoustic keep-outs, edge bands, parts off-board, locked parts unmoved |
| F Placement & assembly | 10 | body gaps, side/height rule, standard angles, test-point coverage |
| G Order & taste | 17 | block compactness, power-flow order, track angle histogram, fill edge quality, via count, wire pads, detour ratio |
| P Power (added later) | — | via inside hot loop, GND under switch node, via current, current density at necks, stitching distance, noisy-to-mic distance |

## KPIs that paid off most

| KPI | Measure | Good / bad |
|---|---|---|
| Return path | fraction of fast-signal length with GND on the adjacent layer; a layer change counts if a GND via is ≤ 1 mm from the signal via | ≥ 0.90 / < 0.85 |
| Hot loop | polygon area input cap – switch – GND return | ≤ 4 / ≥ 12 mm² |
| Decoupling distance | cap pad to served pin, same layer | ≤ 2 / ≥ 5 mm |
| Detour | routed length ÷ straight (or MST) length | ≤ 1.6 / ≥ 2.5 |
| Off-angle segments | segments not at 0/45/90° and not arcs | 0 / many |
| Neck density | current ÷ (neck width × copper thickness) | ≤ 46.5 / > 80 A/mm² |
| Fill shape | fills with jogs < 0.4 mm or non-convex bites | 0 / many |
| Part count | parts in board = expected | exact |

## How to use it as an agent

- Optimise the score **without** breaking any rule the human gave. A KPI gain that breaks a hard rule is a loss.
- Report every change as `KPI a → b` with the sub-scores that moved.
- Try a fix, measure, keep or revert. We reverted several "obvious" improvements that lowered the score:
  - shrinking vias to clear a spacing KPI broke the annular-ring KPI (fab minimum);
  - an automatic fill clean-up made more slivers than it removed;
  - a first pass at straightening off-angle tracks moved them into new clearance violations.
- When a human finds a defect the KPI missed: add a KPI for that defect class the same turn and run it on the **whole** board.
- Keep the remaining gap visible: list which KPIs need a structural move (block relocation) versus local fixes, so the human can decide.

## Outputs worth generating

- `kpi_<tag>.json`: all numbers + coordinates of every defect.
- Hygiene map PNG: all defects drawn on both outer layers.
- Width map per power net: red under IPC 20 °C, orange under 10 °C target, green OK.
- Current-flow map with necks marked.
