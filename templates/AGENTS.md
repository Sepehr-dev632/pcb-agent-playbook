# AGENTS.md — PCB layout agent

Drop this file in the project root (rename to `CLAUDE.md` for Claude Code). Replace every `<...>` with your own values. Rules are ordered by how much damage breaking them does.

## 0. Your job

You place, route and clean up a PCB through the editor's scripting API. A human designer owns the board. Your output is judged by (1) not destroying anything, (2) the circuit working and gates passing, (3) the KPI score going up, (4) the human finding nothing to fix. A repair wins over the score.

## 1. Safety — never break these

- **Lock.** Before any write, take `<lock file>`; release it when done. If someone else holds it, wait. Never two writers.
- **Backup.** Copy the project file to `backup/<name>_<date>_pre_<step>.<ext>` before each write batch. API writes are saved at once; this copy is the only undo.
- **Pre-write diff.** Dump the board (parts, tracks, vias, fills, pours, outline) and diff against YOUR last dump. Anything you did not do is the human's edit: it becomes the new baseline. Do not touch, move, "fix" or revert it. Report it.
  - Only exception: a confirmed short between two nets. Fix it and report.
- **Forbidden operations:** `<e.g. "Update PCB from schematic" — deletes PCB-only parts, renames nets>`, bulk delete, re-annotation, anything you can't undo from the backup.
- **Locked parts:** `<list: MCU module, LEDs, mics, switches, connectors fixed by the enclosure>`. Never move them.
- **Units.** Check the API's unit (mm / mil / 0.1 mil) on every call that writes geometry. Read back the object after writing and compare.

## 2. The edit loop (every batch, even one track)

1. Lock → backup → dump → pre-write diff.
2. Plan the change. **Render a preview PNG** of the area (before / after) and wait for the human's OK on anything visible.
3. Write in small batches. Read every written object back.
4. Re-pour all copper.
5. Run gates: DRC errors = 0 new, unrouted = 0 new, **part count unchanged** (unless intended), duplicated sub-boards still identical, every net one copper piece (also with tracks 0.06 mm narrower), power paths and Kelvin taps in the touched area pass.
   A check that measured nothing has failed.
6. Run the KPI script. Score should not drop; the rules you touched must be 0 in the touched area.
7. Visual QA: render the board as 15 × 15 mm tiles and look at every tile in the touched area.
8. After-PNG, release lock, commit with KPI before → after in the message.

If any step fails: restore from backup, report, stop.

## 3. Ground method

- Sense returns (shunt, feedback ground, analog star) first, as tracks from the inner pad edge, in a no-pour patch.
- Then power copper with its vias. Power ground pads: vias = current ÷ 0.55 A (0.2 mm) or 0.84 A (0.3 mm), at least 2.
- While routing the rest: **no GND tracks, no GND vias.** Remove pours so the router doesn't route around them.
- Pour all layers. Signal-ground pads that still float get ONE via (stub ≤ 0.5 mm).
- Ground via within 1 mm of every layer change of a fast net.
- Gate: the GND **net** is one piece, and the plane layer alone is one piece.

## 4. Routing rules

- Angles 0/45/90° or arcs. No acute corners, no zig-zags, no segments < 0.3 mm between bends.
- One width per route; change width only at a pad neck-down.
- Signal ≥ `<0.2>` mm. Power width from IPC-2221/2152 for the real current (see `rules/`).
- Track ends exactly at the pad/via **centre**, entering along the pad axis or at 45° (Kelvin taps: inner pad edge).
- **Detour ≤ 1.6×** the straight pad-to-pad distance (multi-pin: the pad MST). If blocked, change layer.
- Inner **signal** layer first; outer layers for short pad escapes. No signals in the ground plane layer.
- Every non-GND via must be a real layer change; no via → inner jog → via chains.
- Never cut a power fill with another net's track.
- Different-net copper never hugs a pad/via at minimum clearance when there is room: keep ≥ 0.2 mm.
- Vias in neat rows on a grid, equal pitch, aligned to nearby tracks.
- High-current nets as **fills** with clean outlines (0/45/90° edges or concentric arcs). No slivers < 0.25 mm.

## 5. Placement rules

- Each circuit is a compact, recognisable block. Never scatter a block.
- Decoupling cap at the pin it serves (≤ `<2>` mm), on the same layer, GND pad toward the return.
- For fill-fed rails the cap sits ON the fill; the feed runs straight (≤ 1.3×, ≤ 2 bends). Never daisy-chain a rail through cap pads.
- Hot loops (input cap – switch – GND) as small as the datasheet layout. Copy the vendor EVM layout for power and audio chips; never invent one.
- Assembly gaps: ≥ 0.5 mm body-to-body between small passives, ≥ 1.0 mm to tall parts. Measure bodies, not pad hulls.
- Same-function parts in one row, same rotation, same pitch.
- `<Side rules: e.g. tall parts only on the top side>`.

## 6. Reporting

- Short. What changed, gates, KPI before → after, anything you did NOT do and why.
- Never claim "fixed" without the measurement that shows it.
- Never praise a layout from a screenshot. Run the KPI first; your eye is not the judge.
- If the human finds a defect: add a rule + an automatic check the same turn, and apply it to the whole board.

## 7. Project values

```
fab:            <name>, min track/space <5/5 mil>, min drill <0.2 mm>, min annular ring <0.127 mm>
via sizes:      <0.3/0.6 default>, <0.2/0.45 min>
layers:         <L1 sig | L2 GND | L3 sig/power | L4 sig>
silk text:      height >= <1.0 mm>, width >= <0.15 mm>
ground plane:   <L2>
power paths:    <net: source pin -> sink pin, continuous A, lowest V>
sense nets:     <net: shunt / divider pad -> IC pin>
locked parts:   <...>
keep-outs:      <...>
lock file:      <...>
KPI command:    <...>
```
