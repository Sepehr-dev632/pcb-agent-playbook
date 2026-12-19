# Second-pass prompt (send after the agent reports "done")

```
Review the layout you just finished as a strict senior reviewer who did not design it.

1. Run the full KPI and the hygiene sweep on the whole board. List the 10 worst items with coordinates.
2. Render 15 x 15 mm tiles of both outer layers. Look at every tile for: kinks, off-angle segments,
   width jumps, off-centre pad entries, slivers, overlaps, scattered parts, extra vias, long detours.
3. Fix what you can without moving locked parts or the human's hand edits.
4. All gates must still pass when you stop: DRC no new errors, unrouted 0, part count unchanged.
5. Report: KPI before -> after, what you found, what you fixed, what you left and why.
```
