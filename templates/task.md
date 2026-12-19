# Task prompt template

```
Board: <name>, <layers>, <size/shape>, ~<parts> parts, ~<nets> nets.
Goal of this task: <one block / one net class / one cleanup>.
Fixed: <locked parts, keep-outs, the human's latest hand edits (baseline dump: <file>)>.
Rules: SKILL.md + references/*. Project values: templates/AGENTS.md section 7.
Done means:
  - gates pass (DRC no new errors, unrouted 0, part count <N>, copies identical, GND one piece)
  - KPI not lower than <score>; rules touched are 0 in the touched area
  - preview PNG shown before write, after PNG at the end
Report in <= 5 lines: done / KPI a -> b / gates / not done + why.
```
