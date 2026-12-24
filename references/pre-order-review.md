# Review before the order

Work through this list when the layout is finished and before anybody pays. Every point says **how** to check it. "Looks fine" is not a result: write a number, a list or a file name into the table at the end.

**Where it comes from.** Points marked **(M)** use ideas from an [article by Michael W.](https://x.com/Michaelskywal/status/2136121216729510228), in our words and joined with our own rules. Points marked **(own)** come from our own work; earlier faults are in the [failure log](failure-log.md). We have not run every (M) point on a finished board yet, and no board checked with this list has been built so far.

## 1. Freeze the file

- **One state, one export (own).** Any edit after the export, even one track moved by hand, makes the export worthless. Export again and repeat section 2. Check: the board read back today equals the state the export was made from.
- **Checksum (own).** Write down the SHA-256 of the zip that was reviewed. Compute it again on the file that is uploaded. Different value: stop.
- **The file speaks for itself (own).** A note to the fab may never be read. Check: read the package without any note. Outline, slots, plated and unplated holes, layer order and text must be clear from the files alone.

## 2. Measure the exported files

- **Both ways against the design (own).** Every pad, track, via and area of the design must be in the Gerber, and all copper in the Gerber must belong to an object of the design. One direction alone misses extra copper. Result: two counts, missing and unknown, both 0. Also rebuild the netlist from the package, see [write-and-release-lessons](write-and-release-lessons.md#3-the-reviewer-reads-the-package-not-the-project).
- **Fab limits on the Gerber (M).** Width, gap and ring are measured on the exported shapes, not taken from the design tool. Include gaps inside one net, which a DRC normally skips.
- **Copper pull-back (own).** Cut the copper back round every unplated hole and see whether a net opens or a neck gets too thin. Method and script for this and for gaps inside one net: [gerber-checks-drc-misses](https://github.com/Sepehr-dev632/notes-from-the-bench/tree/main/gerber-checks-drc-misses).
- **Leftover copper (M).** List track ends without a pad or via, doubled tracks, and vias that connect fewer than two layers. Each one goes, or gets a reason. Rule R6 in [routing-rules](routing-rules.md) covers the first two; stitching and heat vias are a valid reason.

## 3. Can it be brought up?

- **Every rail can be measured (M).** List all power nets from the netlist and match them with the test points. Write the expected voltage and its tolerance next to each one **now**. After power-on it is too easy to accept whatever the meter shows. Placement of test points: [placement-rules](placement-rules.md#test-points).
- **Every programmable part (M).** Three answers each: how does the first program get in, how is the part recovered after a failed update, and can that connector or pad be reached once the board is in its case? Check the last one in the 3D model, with the plug in place.
- **Insurance footprints (M).** For each part you are not sure about, ask whether an empty footprint would save a new board: a filter, a pull-up, a bridge. Then ask the opposite: does it do harm when it is fitted, or when it stays empty? Look at both cases in the netlist.

## 4. Can it be assembled and survive?

- **Pin 1 and polarity (M).** Draw the silkscreen with the part bodies on top. The mark must still be visible (rule K04 in [`rules/`](../rules/README.md)). Then list the parts that do the most damage when turned round, and compare each one with its data sheet by hand.
- **Ceramic capacitors near a break-off edge (M).** Bending the board can crack them. List all of them with distance and angle to the edge. Keep them away, with the long side parallel to the edge. Rule F15 has values; they are partly our estimate.
- **Under screws and standoffs (M).** Draw the largest head, washer or standoff on **both** sides and list every copper object below it. Solder mask is not insulation: it can be scratched through. Allowed is only copper of the net the screw may touch.

## 5. Who reviews, and with what

- **List of changed rules (M).** Compare the rule settings of the design tool with those from the start of the project. Every rule that was loosened, switched off or given an exception is listed with its reason. The reviewer gets this list; a clean DRC means nothing without it.
- **Fresh eyes last (M).** The final review goes to a new session or another model. It gets the files, the requirements and the list of changed rules. It is **not** told what was already checked or found, because that steers where it looks. Compare its findings with yours afterwards.
- **Each fault becomes a check (M, and already a rule here).** A fault found once turns into a script that runs on every later board. First run it on the faulty state: it must report the fault. A result of "nothing measured" counts as failed.

## 6. The table for the order

Copy it and fill it in. An empty cell means the board is not ready. "Not applicable" needs a reason.

| Point | Tool or method | Result | Who looked |
|---|---|---|---|
| Board equals exported state | object comparison | | |
| SHA-256, reviewed and uploaded file | checksum tool | | |
| Package clear without a note | reading by a second person or agent | | |
| Design in Gerber / Gerber in design | object comparison, both ways | missing: , unknown: | |
| Width, gap, ring; gaps inside one net | script on the Gerber | | |
| Copper pull-back at unplated holes | script on the Gerber | | |
| Leftover copper | script | | |
| Rails with test point and expected value | netlist against test points | of | |
| First program, recovery, access in the case | table per part, 3D model | | |
| Insurance footprints, fitted and empty | netlist, by hand | | |
| Pin 1 and polarity visible; risky parts | picture with bodies, data sheet | | |
| Capacitors at break-off edges | script, distance and angle | | |
| Copper under screws, both sides | script or 3D model | | |
| Changed design rules | comparison of settings | | |
| Fresh review | new session, not told earlier results | | |

The human releases the order, not the agent.
