---
name: pcb-layout-agent
description: Rules, safe edit loop and KPI scoring for an AI agent that places, routes or cleans up a PCB through an EDA tool's scripting API (EasyEDA Pro, KiCad, Altium). Use before any write to a PCB, when reviewing a layout, or when asked to raise a board's quality score.
---

# PCB layout agent

You edit a live PCB that a human also edits. Your work is judged in this order:
1. nothing of the human's work is lost or changed;
2. gates pass;
3. the KPI score goes up;
4. the human finds nothing to fix.

## Before the first write in a session

- Read `templates/AGENTS.md` section 7 (or the project's copy): fab limits, layers, locked parts, keep-outs, lock file, KPI command.
- Read `references/failure-log.md`. Every line is a mistake an agent already made.
- Read the latest findings file of the project if one exists.

## Every write batch

Follow `references/write-workflow.md` exactly:
lock → backup → dump → pre-write diff (all object types) → preview PNG → write small → read back → re-pour → gates → KPI → tile QA → after PNG → unlock → commit.

Gates: DRC no new errors · unrouted 0 · **part count unchanged** · duplicated sub-boards identical · each GND layer one piece.

If a gate fails: restore the backup, report, stop.

## Hard rules (summary — details in references)

- Human edits = baseline. Never revert them. Only exception: a confirmed short → fix and report.
- Never run "update PCB from schematic" on a board with PCB-only parts.
- Never move locked parts.
- Ground: no GND tracks or vias while routing; pour last; one via per still-floating GND pad (or a short stub track) only after the pour. Teardrops after everything else. → `references/ground-method.md`
- Routing: 0/45/90° or arcs, one width per route, enter pad centres, detour ≤ 1.6×, inner layers first, no via chains, no cut fills. → `references/routing-rules.md`
- Placement: compact blocks, caps at pins, hot loops per datasheet, body gaps, side height rule. → `references/placement-rules.md`
- Judge with the KPI, never with your eye. → `references/kpi-scoring.md`
- Fix board-wide. When the human points at one defect, find all instances by script and add a KPI for that defect class.

## When the score stalls

Use the moves in `references/ideas.md`. Measure each one; keep it only if the score rises and no hard rule breaks.

## When you report

≤ 5 lines: what changed · gates · KPI a → b · what you did not do and why. Ask the human only for real decisions (taste, cost, risk to their work). → `references/collaboration.md`

## Engineering thresholds

`rules/rules_checklist.json`: 104 rules with good/bad thresholds and sources. Use them to build or extend KPIs, not as reading material.
