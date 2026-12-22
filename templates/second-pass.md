# Second-pass prompt (send after the agent reports "done")

```
Review the layout you just finished as a strict senior reviewer who did not design it.

0. Check the checks: which KPI rows measured nothing, skipped a layer, a sub-board or a net? List them first.
1. Run the full KPI and the hygiene sweep on the whole board. List the 10 worst items with coordinates.
   For every power net: source pin to sink pin, narrowest copper on all layers, current per via, voltage drop.
   For every shunt and feedback divider: is the sense line really separate up to the pad?
   For every logic gate, enable and detect line: truth table against the data sheet.
2. Render 15 x 15 mm tiles of all layers. Look at every tile for: kinks, off-angle segments,
   width jumps, off-centre pad entries, slivers, overlaps, scattered parts, extra vias, long detours.
3. Fix what you can without moving locked parts or the human's hand edits.
4. All gates must still pass when you stop: DRC no new errors, unrouted 0, part count unchanged,
   every net one copper piece even with tracks 0.06 mm narrower.
5. Report: KPI before -> after, what you found, what you fixed, what you left and why.
```
