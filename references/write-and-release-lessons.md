# From approved placement to fab package

What we learned while one dense 4-layer board went from an approved placement to a finished fab package. It continues [placement-first-method](placement-first-method.md) and assumes the loop in [write-workflow](write-workflow.md).

Status: the package is a **candidate**. It is not ordered, and nothing here was measured on real hardware. Currents and resistances are calculated.

## 1. Every write goes from one named state to the next

- Each stored read-back of the board gets a name. A batch says which state it was made on. If the board is not in that state, the writer stops.
- Before each write: file copy, comparison with the named state, dry run, and a second look by a script that did not make the batch.
- After it, the board must equal **old state + batch**. The result gets the next name.
- Plan the ground copper with each block, but hold it back and write it last. The places for the vias are then reserved, and no ground track gets in the way.

**Predict the gate values, do not only compare them with the last state.** Our writer refuses to save when more lines are open than before. The ground vias went in before the pours, so they stood alone, and the count rose from 229 to 461. That was expected, but the dry run had not passed the number on. A separate count of the copper pieces gave the same result, and only then was the state saved.

**A stopped write needs a way forward.** The largest batch stopped twice in the middle. We read the half-written board as a state of its own, tried the rest offline and continued from there. The final test stayed the same: old state + batch, object by object. A second agent compared the result with its own dry run.

## 2. The editor changes things by itself

Seen in one EDA tool through its API. Expect something similar in others.

| What the editor did | What it broke | What we do now |
|---|---|---|
| Joined two lines in one direction into a new object once the branch between them was deleted | ids from the plan were gone; the write stopped after 300 deletions | delete in parts of 150, read the board after each part, find joined lines again by position |
| Split lines at pad centres | the object count differed from the plan | compare **copper per net and layer**, not object counts |
| Refused a line of zero length | the write stopped a second time | remove such lines in the dry run |
| Kept an old open-line count for nets made only of vias and areas | closed nets were reported as open | restart the calculation, read until two counts agree |
| Showed "no connection" right after a pour | a false DRC item | read a second time before judging |
| Changed upper and lower case of a net name after a reopen | one net was counted as two | compare names without case, after checking that no two nets differ only by case |

## 3. The reviewer reads the package, not the project

The writer's checks and the writer's mistakes share the same model. So a second agent, with its own reader, took only the files that would go to the fab:

- netlist rebuilt from the copper of all layers and the plated holes, compared with the pad nets: more than 1200 pads, 0 shorts, 0 opens
- every hole in the drill files against the board, place and size
- mask openings, paste, outline
- placement list and parts list against the board: place, side, turn, first pad, quantity

The copper was clean. The **text** was not: two rows of the fab notes were true for the main board only, not for the whole panel. Check the README of a package like any other file.

**Mirrored text.** Four names on the bottom side read backwards. The editor mirrors the bottom layer by itself, and our script had set the mirror flag as well. An overlap check on the real Gerber had passed, because mirrored letters overlap nothing. It was noticed by looking, not by a script. Now a script compares each text in the Gerber with the normal and the mirrored letter shapes. Two more names ran over the board edge; the layer pictures showed that.

**Check the checker.** Two effects of our own readers:

- Stored pour outlines were the centre line of the drawing pen. The real copper was 0.1 mm wider on every side. A bit of ground that looked dead was connected.
- Arcs read in steps of 6° were up to 0.05 mm off. That showed a gap of 0.121 mm that does not exist.

Calibrate the model against one real Gerber, and confirm each tight gap there.

## 4. Via current: rms of the real case, not a forced worst case

Our first model pushed 3 A DC through the power ground pin of a switching converter. The hottest via came out at 235 % of its rating. A larger hole beside the pin brought it to 191 %, and a search found no room for another via.

Then the reviewer worked out what the pin really carries. A low-side switch conducts only part of each period, so the rms current is roughly the inductor current × √(share of the period), ripple left out.

| Case | rms in the pin | Hottest via |
|---|---|---|
| Forced DC, not a real case | 3 A | 191 % |
| Low input voltage | 1.08 A | 68 % |
| High input voltage, normal load | 1.6 A | 101 % |
| High input voltage, input at its limit, extra load | 2.06 A | 131 % |

100 % stands for a 10 K rise in a long via. In the corner case the loaded piece of barrel makes about 0.2 mW, so we accepted it. This is a calculation, still to be confirmed on the bench.

- Use the forced case to **find** weak places and to compare two layouts. Use the rms case to **decide**.
- Write down the operating points. If the current limit changes later, the decision has to be made again.
- Current does not share equally: here the nearest via took 53 % of it. Adding up the ratings hides that.
- Look at the thermal spokes too. Twelve power capacitors had a good via 0.45 mm away, but reached it only through spokes 0.25 mm wide. Short lines of 0.8 to 1.0 mm fixed it.

## 5. One tidy batch at the end

Routing block by block leaves crooked ends and tight gaps. We left them until everything was connected, then cleaned up in one batch: about 1100 objects out, about 1200 in, no net changed, no part moved.

| Measure | Before | After |
|---|---|---|
| Copper pairs closer than 0.2 mm | 272 | 53 |
| Line ends or bends beside the middle of a pad | 204 | 4 |
| Same, beside the middle of a via | 91 | 3 |
| Width jumps inside a line | 22 | 1 |
| Ground strips thinner than 0.3 mm | 35 | 5 |
| Fast lines with ground below them | 71 % | 97 % |
| Layout score, 0 to 100 | 73.0 | 83.6 |

**Tidying is not harmless.** The same batch left four slits inside single nets, which the DRC does not report, and removed a ground strip that shielded a sensitive line. One power path went from 1.79 to 2.21 mΩ (limit 3). The repair of the slits then put two vias inside a switching loop, and the score fell to 82.9 until they moved again. Run **all** checks after a tidy batch, with the state before it as the baseline.

**What tidying cannot reach.** About 10 points of the score depend on the placement. The final score was 84.2. Our earlier layout of nearly the same circuit had reached 88.4 with the same tool, so the new way did not give a higher score.

## 6. Checklist

- [ ] Batch names the state it was made on; the board is in that state
- [ ] Expected open lines and DRC items come from the dry run
- [ ] Long deletions in parts, ids read again after each part
- [ ] Result compared as copper per net and layer
- [ ] Way to continue after a stopped write is known before the first long write
- [ ] Text in the real Gerber: not mirrored, not over the edge, not on pads
- [ ] Second agent rebuilt the netlist from the package files
- [ ] Fab notes true for the whole panel
- [ ] Via load judged at rms currents, operating points written down
- [ ] All checks repeated after the tidy batch
- [ ] The human releases the order
