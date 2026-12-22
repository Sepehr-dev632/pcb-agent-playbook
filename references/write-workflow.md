# Write workflow

An AI agent writing into a live PCB that a human also edits by hand is the single biggest risk in this whole setup. Every step below exists because something went wrong without it.

## The loop

```
lock ─► backup ─► dump ─► pre-write diff ─► plan ─► preview PNG ─► (human OK)
   ─► write (small batch) ─► read back ─► re-pour ─► gates ─► KPI ─► tile QA
   ─► after PNG ─► unlock ─► commit
```

### 1. Lock (single writer)

- One lock file (e.g. `chats/eda.lock`) holding who writes and since when.
- Human GUI edits count as a writer too: the human tells the agent before editing, or the agent re-dumps before every batch anyway (step 4 catches it).
- Several agents (designer, inspector, manager) may **read** at once; only one writes.

### 2. Backup

- Full copy of the project file before each batch: `backup/<project>_<date>_pre_<step>`.
- Many editors save every API write at once, with no undo across the API. The file copy is then the **only** way back. Check that the copy opens and has the right size before you write.

### 3. Dump

Export everything to JSON through the API: parts (designator, footprint, x, y, rotation, layer, locked), pads, tracks, arcs, vias, fills, pours, keep-outs, board outline, and the net list.

### 4. Pre-write diff

Compare the fresh dump against the agent's own last dump:

| Diff result | Meaning | Action |
|---|---|---|
| Same | nobody touched it | go on |
| Changed, not by the agent | the human edited by hand | adopt as baseline, don't touch that area, report |
| Missing objects | deleted (by the human, or by an accident) | stop, ask, compare with the backup |
| New short between nets | a real defect | fix it and report (the one exception) |

**Diff all object types, components included.** Our first diff covered only tracks and vias. A part the human had moved by hand was moved back by the agent's next batch.

### 5. Preview before write

Render the planned change offline (Python + the dump → PNG, before/after side by side) and show it. The human corrects the picture in seconds. Fixing it in the editor afterwards costs a full write cycle.

Mark on the preview: courtyard overlaps, body gaps < limit, and copper that would move.

### 6. Write

- Small batches (one block, one net class).
- After every write, **read the object back** and compare position, size and shape. We found an API call that round-tripped units wrongly: a pad written as `0.6 mm` came back as `0.015`. The hole was fine, so DRC was silent.
- Moving a part through the API may drag attached track ends. Dump again after part moves, before you use a delete list made earlier.
- Rewriting vias or tracks in bulk can clear their net name. Compare the nets of all rewritten objects.
- Bulk deletes can fail silently. Delete one by one, then count what is left.
- Changing a pour can change pour priorities and clearances. Compare both, and the pieces of every plane, before and after.

### 7. Re-pour and gates

| Gate | Check |
|---|---|
| DRC | no *new* errors vs the last accepted run (waived items listed with reason) |
| Unrouted | no new ratsnest lines |
| **Part count** | equals the expected number. Ratsnest can't see a deleted part: its nets disappear with it. |
| Copies | duplicated sub-boards (panel copies) diff to zero against each other |
| One piece | every net is one copper piece through all layers, also with all tracks 0.06 mm narrower |
| Plane | the ground plane layer has not gained pieces |
| Power and sense | paths and Kelvin taps in the touched area pass ([power-and-sense](power-and-sense.md)) |

### 8. KPI and tile QA

- Run the scoring script (see [kpi-scoring](kpi-scoring.md)). Touched-area rule counts must be 0 and the total should not drop. A repair of a gate or of the circuit itself is kept even if the total drops; say so in the report.
- Render the board as 15 × 15 mm tiles, both outer layers, and inspect every tile you touched the way the human would: kinks, odd angles, width jumps, off-centre entries, overlaps, slivers.

### 9. Commit

Commit message carries KPI before → after and the gate results. Keep the before/after PNGs next to the findings file.

## Forbidden operations

- **"Update PCB from schematic"** (or any forward annotation) when the PCB holds parts that exist only in the PCB (panel copies, mechanical parts). It deletes them. The same goes for boards whose nets were renamed per copy: the import renames them back. Bring schematic changes in by script and diff.
- Bulk delete / "clear all tracks" on a shared board.
- Writing while the human has unsaved GUI edits.

## A standing log

Keep one `FINDINGS_<date>.md` per day: what was changed, every gate result, every waived DRC item with the reason, and every incident with its root cause. The next session (or the next agent) starts by reading it.
