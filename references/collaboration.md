# Working with the human (and other agents)

## Roles that worked

| Role | Does | Never does |
|---|---|---|
| Designer agent | the only writer; places, routes, runs gates and KPI | writes without the lock |
| Inspector agent | full-board audit before big routing rounds; produces a fix list with coordinates | writes to the board |
| Manager agent | talks to the human, splits work, checks every fix claim against the KPI | edits the board itself |
| Human | owns taste and final decisions; edits by hand when faster | — |

## Rules

- **Human edits are the new baseline.** Never revert them, even if your version scored better. Tell them the number; let them decide.
- **Preview before write** for anything visible. A PNG with before/after and marked overlaps.
- **Ask only real decisions.** Taste, cost, risk to their work. Anything measurable you decide by the KPI.
- **Short reports.** `done / KPI a → b / gates / what I did not do`. No essays.
- **Never say "fixed" without the measurement.**
- **When the human points at one defect,** find every instance board-wide by script, fix all, and add a rule so they never see it again.
- **Their time is the scarce resource.** Every basic slip they have to catch costs more than an extra check would have.
- **Batch secondary requests.** Small side requests are queued and applied in the next write cycle, not one cycle each.

## Taste is a spec

Turn every comment about looks into a measurable rule:

| Human says | Rule |
|---|---|
| "messy" | same-function parts in rows, same rotation and pitch |
| "too many vias" | via count KPI; each non-GND via must be a real layer change |
| "crooked fill" | fill edges 0/45/90° or concentric arcs; jog < 0.4 mm = defect |
| "wiggly track" | segments < 0.3 mm between bends = defect |
| "this goes all the way around" | detour ratio |
| "too close for my iron" | body gap table |
