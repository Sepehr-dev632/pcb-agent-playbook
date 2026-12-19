# Failure log — what went wrong and the rule it produced

Read this before your first write. Every line is a real incident from an agent working on a live 4-layer board.

| # | What happened | Root cause | Rule now |
|---|---|---|---|
| 1 | The agent moved a test pad back after the human had moved it by hand | pre-write diff compared tracks and vias only | diff **all** object types, components included |
| 2 | 10 resistors, 12 vias, 2 fills and 12 tracks of a duplicated sub-board vanished; ratsnest showed nothing | the deleted parts took their nets with them; nobody counted parts | part-count gate + copy-vs-copy diff after every write |
| 3 | Pads written as 0.6 mm came back as 0.015 | unit round-trip inside the API's modify call; hole OK so DRC silent | read back every written object; normalise pad shapes by script |
| 4 | Agent praised a cap position from a screenshot; KPI showed the hot loop doubled (4.2 → 8.7 mm²) | judged by eye | never judge layout quality before running the KPI |
| 5 | Previews shown as "clean" had courtyard overlaps; the human caught them | preview script didn't check bodies | preview marks overlaps and body gaps automatically |
| 6 | A human's hand-drawn fill shorted a rail to GND | fill edge 0.6 mm too far over a pad | confirmed shorts are fixed without asking, then reported |
| 7 | A track cut an inner fill and was patched with vias + jumper while the next inner layer was empty | router took the first free path | never split another net's fill while a free layer exists |
| 8 | Signals crowded the outer layers; inner layers nearly empty | default router layer order | inner layers first |
| 9 | 40 mm route between pads 4 mm apart | router snaked around a block | detour ≤ 1.6×, else change layer |
| 10 | Via carpet of GND vias, fragmented plane | GND routed like a normal net | ground method: route, pour, then one via per floating pad |
| 11 | Rail daisy-chained through cap pads in a 10-segment zig-zag | caps placed first, track threaded through them | caps sit on the fill; straight feed ≤ 1.3× |
| 12 | Tall fuse placed on the lid side | no height rule per side | side/height rule checked before write |
| 13 | Rule fixed in one region, same defect left in another | fix scoped to where the human pointed | every rule and KPI covers the whole design |
| 14 | "Optimisation" lowered the score | change not measured before keeping | measure → keep or revert |
| 15 | Serial port hung the tool for minutes | opened a Bluetooth virtual COM port | identify ports by VID/PID before opening |
| 16 | Sub-board copy differed from the original after the human edited only one | no mirror step | after a human edits one copy, mirror to the others and diff to zero |
