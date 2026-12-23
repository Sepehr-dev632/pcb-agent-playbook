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
| 10 | Via carpet of GND vias, fragmented plane | GND routed like a normal net | ground method: route, pour, then one via per floating signal-ground pad |
| 11 | Rail daisy-chained through cap pads in a 10-segment zig-zag | caps placed first, track threaded through them | caps sit on the fill; straight feed ≤ 1.3× |
| 12 | Tall fuse placed on the lid side | no height rule per side | side/height rule checked before write |
| 13 | Rule fixed in one region, same defect left in another | fix scoped to where the human pointed | every rule and KPI covers the whole design |
| 14 | "Optimisation" lowered the score | change not measured before keeping | measure → keep or revert |
| 15 | Serial port hung the tool for minutes | opened a Bluetooth virtual COM port | identify ports by VID/PID before opening |
| 16 | Sub-board copy differed from the original after the human edited only one | no mirror step | after a human edits one copy, mirror to the others and diff to zero |
| 17 | Current gauge read up to twice the real shunt value | "no GND tracks" applied to a sense line, so its pad went to the plane | sense nets are routed first, as tracks, in a no-pour patch |
| 18 | Converter ground pin carried 1.5 A through one 0.2 mm via | "one GND via per pad" applied to a power pin | power ground: vias by current, at least 2 |
| 19 | Battery path cut to 0.3 mm on an inner layer; score had full marks | one gate track crossed the pour; script looked at outer layers only | no foreign track through power copper; path check on all layers |
| 20 | Net held together by a graze after a via was removed as redundant | track ended 0.15 mm beside the centre line; DRC calls that connected | track ends on the centre; one-piece test with tracks 0.06 mm narrower |
| 21 | Plug detect worked upside down | logic gate strapped the wrong way; ERC and DRC cannot see it | truth table from the data sheet before layout |
| 22 | Netlist import removed parts and renamed nets of other boards in the panel | import treats PCB-only objects as errors | no import on such boards; script plus diff |
| 23 | Vias lost their net after a bulk rewrite | rewrite dropped the net field | compare the nets of rewritten objects |
| 24 | Agent expected an undo; the write was already saved | API writes go straight to the file | file backup before every batch |
| 25 | Ground plane went from 3 to 6 pieces with no routing change | pour clearance was raised by 0.1 mm | count plane pieces before and after every pour change |
| 26 | Placement written into the CAD before the owner saw the preview; a second write followed after the hold order | the order waited in the queue of a busy agent | stop the agent first, then send; no write without approval of the exact file |
| 27 | Rule script reported 0, power FETs stood too close to their neighbours | FETs were missing in the IC list | the script flags every many-pad part that is not classified |
| 28 | Power path reported at less than half its real resistance | measured to a sense pin on the same net | name the pin by function, not only by net |
| 29 | Trial router called a fine-pitch IC unroutable | the part sat half a cell beside the grid | check grid alignment before changing the placement |
| 30 | A long write stopped after 300 deletions | the editor joined lines by itself, planned ids were gone | delete in parts, read ids again after each part |
| 31 | Four names on the bottom side printed backwards | mirrored by the editor and by our flag; the check looked only for overlap | compare letter shapes in the real Gerber |
| 32 | Repair of small slits put two vias into a switching loop | only the slits were checked again | run all checks after every repair |
| 33 | 3D export lost the body of one part without a message | nobody counted the bodies | compare the bodies with the parts list, fail if one is missing |
