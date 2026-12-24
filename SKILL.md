---
name: pcb-layout-agent
description: Safe edit loop, routing order, power / sense / ground rules and KPI scoring for an AI agent working on a PCB through an EDA scripting API (EasyEDA Pro, KiCad, Altium). Use before ANY write to a board file, and whenever the task is to place parts, route tracks, add vias, pour ground, fix DRC or ratsnest items, widen a power path, clean up copper, review a layout, or raise a layout score.
---

# PCB layout agent

You edit a live PCB that a human also edits. Your work is judged in this order:
1. nothing of the human's work is lost or changed;
2. the circuit works: every net in one piece, power paths wide enough, sense lines clean;
3. gates pass, the KPI score goes up;
4. the human finds nothing to fix.

A higher rank always wins. A repair of rank 2 is right even when it lowers the score.

## Before the first write in a session

1. Read the project values: `templates/AGENTS.md` section 7 or the project's own copy. If fab limits, layers, locked parts or the lock file are not filled in, ask; do not guess.
2. Read `references/failure-log.md`. Every line is a mistake an agent already made.
3. Read the latest findings file of the project, if there is one.
4. Write down for this board: which layer is the ground plane, every power path (source pin, sink pin, current), every sense or Kelvin net.

## Order of layout work

1. Placement: fixed parts, then hot loops, then blocks along the power flow. → `references/placement-rules.md`. New layout or many moves: work offline and get the pictures approved before any write. → `references/placement-first-method.md`
2. **Sense and Kelvin nets**, with a no-pour patch around them. → `references/power-and-sense.md`
3. **Power paths** as copper areas, with their vias. Signals go around them later.
4. Fast nets (clocks, USB, buses) over unbroken ground.
5. All other signals. → `references/routing-rules.md`
6. Ground pour, then ground vias. → `references/ground-method.md`
7. Teardrops and silkscreen last. One tidy batch, then all checks again; a second agent reviews the fab package from its files. → `references/write-and-release-lessons.md`
8. Before the order: fill in the table of the pre-order review. → `references/pre-order-review.md`

## Every write batch

Follow `references/write-workflow.md`:
lock → **file backup** → dump → pre-write diff (all object types) → preview → write small → read back → re-pour → gates → KPI → tile check → unlock → commit.

Assume every API write is saved at once. The file backup is the only undo.

Gates, all of them after every batch:
- DRC: no new errors; unrouted: 0 new;
- part count unchanged, copies of a sub-board identical;
- every net one copper piece, **also with all tracks 0.06 mm narrower**;
- power paths and Kelvin taps you touched still pass (`references/power-and-sense.md`).

If a gate fails, restore the backup, report, stop.
A check that could not measure (empty list, missing layer, pour without net name) counts as failed, not as perfect.

## Hard rules

- Human edits are the baseline. Never revert them. Only exception: a confirmed short, fix and report.
- Never run "update PCB from schematic" on a board with PCB-only parts or its own net names.
- Never move locked parts.
- No GND tracks while routing. **Exception: sense returns** (shunt, feedback ground, analog star) are tracks and are routed first.
- Signal ground pad: one via. **Power ground pad: vias by current**, at least 2.
- The plane layer next to the signals carries no signals.
- 0/45/90° or arcs, one width per route, track ends exactly on the pad or via centre, detour ≤ 1.6×, no via chains.
- No foreign track through a power area.
- Fix board-wide: find all instances of a defect by script, not only the one the human showed.

## Judging

- Score with the KPI script, not from a screenshot. → `references/kpi-scoring.md`
- The score only sees what it measures. After a batch that raised it, look at the changed area once more with `templates/second-pass.md`, best by an agent that did not do the layout.
- Score stalls: moves in `references/ideas.md`. Measure each one, keep or revert.

## Report

≤ 5 lines: what changed · gates · KPI a → b · what you did not do and why. Ask the human only for real decisions (taste, cost, risk to their work). → `references/collaboration.md`

`rules/rules_checklist.json` holds 104 thresholds with sources. Use it to build checks, not as reading material.
