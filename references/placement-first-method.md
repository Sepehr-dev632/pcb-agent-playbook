# Placement first, offline, then route

A way to design a dense board with AI agents: decide what is fixed, solve the placement as data outside the CAD, prove on paper that it can be routed, let the human approve pictures, and only then write and route.

Why: on our earlier layout parts kept moving while tracks existed. The log shows it again and again over about a week: move a part, rip its tracks, draw them again. Moving a part in a file costs nothing.

## 1. Freeze before you place, and again before you route

Write one list and let the human sign it:

- **Fixed parts**, each with the reason: set by the housing, by the user (keys, LEDs), by a cable. A script checks after every version that none moved.
- **Mechanical contact map** from the enclosure model: screw seats, posts, ribs, ledges, height limit per zone and side. Test every part body, and through-hole leads on the far side.
- **Wire pads and connectors first.** They pull the power path with them. Settle them with the enclosure owner before the placement.

We broke the last rule. The wire pads moved to another edge after our third version was finished, so the fuse, the shunt and their surroundings had to be placed again.

## 2. Placement is data

- Export the board once: footprints, pads, nets, outline. Work on that model only.
- One JSON per version: part → x, y, rotation, side. Never overwrite one. Review and commit it by name and hash.
- **No write into the CAD before the owner has seen pictures**: both sides with part names, and old and new next to each other.
- Read the board back after the write: every part, every pad position, every pad net against the netlist.
- Trap: angles of parts on the bottom side. Our model and the CAD differed by 180° for each part that changed side. Compare pad positions, not angles.

Compare versions with one script for all of them, the present board included: current × length of the power paths, hot loop area, decoupling distance, crossings, distance from noisy to sensitive parts. List what got **worse** as well.

## 3. The owner's taste as code

The owner gave two rules by eye. We made them checks, and the number of findings has to be 0:

| Check | Before | After |
|---|---|---|
| Clear zone around ICs: 1.0 mm pad to pad, 0.8 mm for bypass and loop parts | 35 | 0 |
| No part on the other side under exposed pads and pin rows of the four main ICs | 14 | 0 (one key excepted, fixed by the housing) |
| Neighbours exactly in line, not 0.02 to 1.0 mm off | 43 | 0 |
| Equal pitch in every row | 9 | 0 |

Two more rules of the same kind: all ICs on one side, and a real gap between the silk frames of capacitors.

A solver that stores a row as "line + start + k × pitch" keeps rows exact while it searches for gaps. Moving single parts does not.

**The rules have a price.** Our worst hot loop grew from 5.1 to 5.8 mm². Show such numbers with the pictures.

**A second agent measures again with its own code**, not with a rerun of the first script. With 0 findings in the rule script, the reviews still found:

- Power FETs in IC-like packages were not in the IC list, so nobody checked them.
- The rule measured pad to pad. At ends without pins the plastic was up to 0.35 mm closer than the rule intends.
- The gap between two wire pads was measured with square solder areas and gave 3.0 mm. With the real rectangles it was 2.78 mm in the worst orientation. Measure all orientations.
- Distances were taken to "a pin of the net", twice to a sense pin on the same net. The path to the power pin was longer. Name the pin by function.

[`scripts/placement_check.py`](../scripts/placement_check.py) is a small, neutral version of these checks, written for this repository.

## 4. Route on paper

Run a coarse grid router over the **whole** netlist before the first real track. Ours used a 0.1 mm grid, put the power paths down first as copper areas, then all signals, and gave each ground pad its own via. The result is a test of the placement. It is not the layout.

- Route the present board with the same tool as a control.
- Route a few **variants with parts shifted by a few tenths of a millimetre**. A placement that works only in one exact position is too tight.
- The list of open connections shows where to open a block. An early dense version left 24 of 284 connections open, all from one block. With room for vias in that block the next version routed completely, but only two of five slightly shifted copies did. So it was still too tight, and the version after it was opened further.

**False alarm.** Two of five variants had 4 open connections each, all at one IC with 0.4 mm pitch. The shift had put it half a grid cell beside the grid, so the router could not enter its pins. Moved by 0.05 mm, both variants had 0 open. Check the grid before you change the placement.

**Say what stays open.** For version 5 the placement itself and four of five variants routed completely. The fifth left 5 connections open and was not repaired.

Not modelled: impedance, quality of the ground pour, silkscreen.

## 5. Many agents, one writer

| Role | Task |
|---|---|
| Placement agent | versions, pictures, trial router; the only writer |
| Reviewer | read-only, own scripts; must-fix and should-fix with coordinates |
| Routing planner | plan and block scripts while the placement is still in review |
| Mechanics agent | contact map, wire places |
| Manager | carries decisions, gives the "go" |

The writer uses **one driver script** for all writes:

1. Dry run is the default. A live write needs an explicit flag, the lock and the right document id.
2. It stops before writing if the board is not exactly the expected old state.
3. It checks the batch offline, with poured copper. **A batch that fails is not written.**
4. It saves only if the board afterwards is old state + batch and the DRC shows nothing new.
5. One file snapshot per block, and an undo batch that leads back.

Test the driver with seeded faults: wrong document, foreign change, short, area in the wrong order, via beside its track, wrong net. Our set has 19 cases on a stand-in for the CAD. The real pour and the running times cannot be tested this way, so make the first live batch tiny.

**Our mistake:** the placement was written into the CAD before the owner had seen the preview, although they had asked for the preview first. The order to hold was sent, but messages to a busy agent wait in a queue, and it wrote once more before reading it. The snapshot made this harmless. **Stop the agent first, then send the message.** Our proposal, not built yet: the driver asks for an approval file, so that a late message cannot matter.

## 6. Routing plan in blocks

Write the plan while the placement is in review, with pins and widths instead of coordinates where possible. Each block has a condition that a script can test:

| Block | Content | Pass when |
|---|---|---|
| A | Sense lines and their no-pour areas | one tap at each end, nothing else joins, also after an offline pour |
| B | Main power paths | planned widths met, no foreign track inside, no new DRC item |
| C | Remaining rails and their vias | same, current per via below the limit |
| D | Sub-boards and connectors | no open line there except ground |
| E | Fast lines | closed ground beside them, detour ≤ 1.6× |
| F | Other signals | no open line except ground |
| G | Ground pours, ground vias, stitching | no open line, plane in one piece |
| H | Silkscreen, score, voltage drop, netlist, fab files | all gates pass |

Reserve the areas for power vias from the start. Details: [power-and-sense](power-and-sense.md), [ground-method](ground-method.md), [write-workflow](write-workflow.md).

## 7. Checklist

- [ ] Fixed parts listed with reasons and signed by the human
- [ ] Contact map tested, wire pads and connectors settled
- [ ] Version saved as its own file, nothing written into the CAD
- [ ] Rule check 0 findings, every exception named
- [ ] Every IC-like package in the IC list; pads **and** bodies measured
- [ ] Second agent measured with its own code: no must-fix
- [ ] Trial routing complete, variants tried, open connections explained
- [ ] What got worse is written next to the pictures
- [ ] Human approved **this** version (name and hash)
- [ ] Routing plan has a pass condition per block
- [ ] Driver tested with seeded faults, snapshot taken

Prompt to copy: [`templates/placement-first.md`](../templates/placement-first.md)

## What is measured and what is not

- One board, one night (22 to 23 December 2026): placement versions 3, 4 and 5, each reviewed by a second agent, between 22:20 and 01:50, when the owner approved version 5. Versions 1 and 2, the offline model and the trial router were made earlier on 22 December.
- Routing followed on the same day: about nine hours from the approved placement (01:50) to a finished candidate package (10:50), reviews and a tidy batch included.
- Parts still moved after routing had begun: 14 for a cable connector, a row of 3 away from a nut, and one by 0.1 mm. The first move came before the signal lines, which kept it cheap.
- **This is no proof that the method is faster.** It is one board, we knew the circuit from the earlier layout, and we have no comparable time for that one. The final layout score was not higher either. What came after the placement: [write-and-release-lessons](write-and-release-lessons.md).
- The paper router says "routable", not "well routed".
