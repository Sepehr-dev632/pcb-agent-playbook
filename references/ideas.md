# Ideas for better results

Ideas that improved our layouts, plus ones we plan to try. Use them as moves when the score stalls.

## Process ideas that worked

- **Score-driven loop.** Make the KPI script the objective. Propose → measure → keep or revert. Most real gains came from small measured batches.
- **Preview renders from the dump.** A Python renderer working on the JSON dump is faster than the editor and lets you show 3 options side by side.
- **Tile QA.** 15 × 15 mm tiles force you to look at every corner the way a reviewer does. Defects hide in full-board renders.
- **Diff duplicated sub-boards.** Panels and copies drift. A copy-vs-copy diff catches lost parts instantly.
- **Per-day findings file.** Next session starts warm; incidents get a root cause instead of a shrug.
- **Waiver list.** Known, accepted DRC items with a reason. "No new DRC items" is then a real gate.
- **Turn taste into numbers.** Every visual complaint becomes a KPI (see [collaboration](collaboration.md)).
- **Second pass by a different agent.** It found the faults 17 to 21 of the [failure log](failure-log.md) after the designer agent had reported "done". (See [`templates/second-pass.md`](../templates/second-pass.md).)
- **Power-path audit and one-piece gate.** Two small scripts on the dump, under a minute ([power-and-sense](power-and-sense.md)).
- **GND transition credit.** Counting a nearby GND via as part of a signal's layer change made the return-path KPI match real engineering judgment, and pointed exactly where to add 10 return vias.

## Layout moves that raised the score

- Add a GND via next to each fast-signal via that changes reference layer.
- Pull decoupling caps onto the same layer as the pin, GND pad toward the plane via.
- Replace wide tracks on high-current nets with clean fills; then find and widen the narrowest neck.
- Move a switcher's GND return so the hot loop closes on the same layer.
- Straighten off-angle segments in small careful passes; re-check clearance after each.
- Put copper under the switch node only where the datasheet wants it (GND under SW node/inductor on the adjacent layer).

## Ideas to try next

- **Block move simulator.** Before moving a whole block, simulate the move on the dump and re-score; only move when the score gain beats the rework.
- **Measured vs guessed tags.** Every dimension in notes marked `measured` (footprint file, datasheet) or `guess`.
- **Autorouter for leftovers only.** Hand-plan structural routes (power, buses) locked, then let an autorouter finish the leftovers inside keep-outs.
