# pcb-layout-agent — a skill for AI agents that design PCBs

A drop-in **skill** (Claude Code / Codex / any agent that reads `SKILL.md` or `AGENTS.md`) for agents that place, route and clean up PCBs through an EDA tool's scripting API.

Built from a real project: an agent driving EasyEDA Pro on a dense **4-layer mixed-signal board with a few hundred parts**, while the human designer edited the same board by hand. Most public AI-PCB demos are 50–300 parts and stop at "DRC clean". This skill is about what goes wrong after that, at scale, with a human in the loop.

Tool-neutral: the rules work for EasyEDA Pro, KiCad, Altium or anything an agent can script.

## Install

```bash
# Claude Code (project skill)
git clone https://github.com/Sepehr-dev632/pcb-agent-playbook .claude/skills/pcb-layout-agent
# then copy templates/AGENTS.md to your project root and fill section 7
```

For other agents: point them at `SKILL.md`, or paste `templates/AGENTS.md` into your agent instructions.

## What the agent gets

| File | For the agent |
|---|---|
| [`SKILL.md`](SKILL.md) | Entry point: priorities, the edit loop, hard rules, when to read what |
| [`references/write-workflow.md`](references/write-workflow.md) | Lock → backup → diff → preview → write → gates → KPI → commit |
| [`references/power-and-sense.md`](references/power-and-sense.md) | Kelvin taps, power-path check, vias by current: routed before any signal |
| [`references/ground-method.md`](references/ground-method.md) | Three kinds of ground pads, pour last, whole plane |
| [`references/routing-rules.md`](references/routing-rules.md) | Hard routing rules, each with a number and a check |
| [`references/placement-first-method.md`](references/placement-first-method.md) | Placement as data, taste as code, trial routing on paper, one writer: before the first real track |
| [`references/write-and-release-lessons.md`](references/write-and-release-lessons.md) | Named states, what the editor changes by itself, review of the fab package, via current, the tidy batch |
| [`references/pre-order-review.md`](references/pre-order-review.md) | Checklist before the order: each point with how to check it, and a table to fill in |
| [`references/placement-rules.md`](references/placement-rules.md) | Blocks, decoupling, hot loops, assembly gaps, side heights |
| [`references/kpi-scoring.md`](references/kpi-scoring.md) | 0–100 score with gates: the agent's objective function |
| [`references/failure-log.md`](references/failure-log.md) | 33 real incidents, root cause, and the rule each produced |
| [`references/collaboration.md`](references/collaboration.md) | Roles, human edits as baseline, turning taste into numbers |
| [`references/ideas.md`](references/ideas.md) | Moves that raised the score, and ideas to try next |
| [`rules/`](rules/README.md) | 104 engineering thresholds (good/bad) with sources, JSON for scripts |
| [`scripts/`](scripts/) | `placement_check.py`: clear zones, exact rows, equal pitch from a JSON file, with tests |
| [`templates/`](templates/) | `AGENTS.md` project values, task prompt, placement-first prompt, second-pass self-review prompt |

## The ideas that mattered most

1. **Single writer + pre-write diff of every object.** The human's hand edits are the baseline; the agent never reverts them.
2. **Part-count gate.** Deleted parts take their nets with them, so the ratsnest stays silent.
3. **Preview PNG before write.** The human fixes a picture in seconds.
4. **A KPI script is the objective.** DRC 0 is a gate, not the goal. Never judge a layout by eye.
5. **Every human complaint becomes a board-wide KPI** the same day.
6. **A score is blind where it does not measure.** Ours was 85 of 100 with a cut power path behind it. An empty result is a failed check.
7. **Solve the placement offline first.** Moving a part in a file is free, moving it under tracks is not.

## Honesty

- From one project, December 2026; the board was still in layout when this was published.
- The placement-first method is newer: one board, about nine hours from the approved placement to a fab package. Not ordered or built yet, and its layout score was not higher than that of our earlier layout.
- Fab numbers are examples. Use your fab's.
- Thresholds marked "estimate" in `rules/` are engineering judgment, not a standard.
- No product data: no schematics, part lists or company information.

## License

Docs CC BY 4.0, scripts MIT. See [`LICENSE`](LICENSE).

More notes: [notes-from-the-bench](https://github.com/Sepehr-dev632/notes-from-the-bench).

Author: Sepehr Ramezani · [LinkedIn](https://www.linkedin.com/in/sepehr-ramezanidev632) · [Hackaday.io](https://hackaday.io/Sepehr-dev632)
