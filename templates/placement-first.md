# Placement-first prompt template

Fill the brackets. Send part 1 to the placement agent, part 2 to a different agent.

## Part 1: placement

```
Board: <name>, <layers>, <outline>. Offline work only: use the export <file>. Do not call the CAD.

Frozen, never move: <part: reason>, ...
Mechanics: contact map <file>, height limits <side: mm>, wire pads and connectors <file, approved on date>.
Power paths: <net: from pin, to pin, current>. Sense nets: <net: from pin, to pin>.
Noisy parts: <list>. Sensitive parts: <list>.

Rules, findings must be 0:
- clear zone around every IC-like package, FETs included: <1.0> mm, bypass and loop parts <0.8> mm,
  measured on pads and on bodies, in every orientation
- small neighbours exactly in line, equal pitch in a row
- ICs on side <top>, silk gap for capacitors <0.1> mm

Deliver version <n>:
1. placement_<n>.json (part: x, y, rotation, side); never overwrite an older version
2. pictures of both sides with part names, and old next to new
3. table old / new with the same script, and a list of what got worse
4. trial routing of the whole netlist: open connections, then <5> variants with parts shifted by up to <0.4> mm.
   Check grid alignment before you call a part unroutable.
5. every exception to a rule, with the reason

Then stop. No write into the CAD before you get "go" for this exact file (name and hash).
```

## Part 2: review

```
Review placement_<n>.json, read-only. You did not design it.
Measure with your own code. Run the author's rule script only as a cross-check.
Name pins by function: distance to the power pin, not to a sense pin on the same net.
Ask what the rule script cannot see: parts missing in its lists, bodies against pads, other orientations, the other side.
Report: must-fix / should-fix / fine, each with number and coordinates. Then what you did not check.
```
