# Task prompt template

```
Board: <name>, <layers>, <size/shape>, ~<parts> parts, ~<nets> nets.
Goal of this task: <one block / one net class / one cleanup>.
Power paths and sense nets touched: <net, from pin, to pin, current>.
Fixed: <locked parts, keep-outs, the human's latest hand edits (baseline dump: <file>)>.
Rules: SKILL.md + references/*. Project values: templates/AGENTS.md section 7.
Done means:
  - gates pass (DRC no new errors, unrouted 0, part count <N>, copies identical, every net one piece, power paths and Kelvin taps ok)
  - KPI not lower than <score> (a repair may lower it: say why); rules touched are 0 in the touched area
  - preview PNG shown before write, after PNG at the end
Report in <= 5 lines: done / KPI a -> b / gates / not done + why.
```
