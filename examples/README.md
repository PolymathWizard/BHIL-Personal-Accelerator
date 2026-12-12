# Worked example

A complete run for **Maya**, an invented operations manager at a twelve-person design studio. Every file here is synthetic. No real person or company is described.

![Ten tasks in, one 10X candidate out, two held back by gates](../docs/assets/figures/png/SG06_worked-example.png)

| File | What it is | Made by |
| --- | --- | --- |
| [`maya-week-log.csv`](maya-week-log.csv) | Four weeks of time log: date, task, minutes | Written by hand |
| [`maya-inventory-draft.csv`](maya-inventory-draft.csv) | Draft inventory with frequency and duration filled in | `accelerate.py timelog` |
| [`maya-tasks.csv`](maya-tasks.csv) | The scored inventory: the draft plus the five judged columns and two tasks Maya described | Written by hand |
| [`maya-opportunities.md`](maya-opportunities.md) | Ranked opportunity list with the arithmetic | `accelerate.py score` |
| [`maya-placement.json`](maya-placement.json) | Six dimension scores with evidence tags | Written by hand |
| [`maya-placement.md`](maya-placement.md) | Index, level and confidence | `accelerate.py place` |
| [`maya-package.md`](maya-package.md) | The finished Intermediate package | Written by hand from the above |

The three generated files are rebuilt by `python3 tools/build.py` and checked by the drift gate, so the example cannot fall out of step with the rules.

## Reproduce it

```bash
python3 accelerate.py timelog examples/maya-week-log.csv
python3 accelerate.py score examples/maya-tasks.csv
python3 accelerate.py place examples/maya-placement.json
python3 accelerate.py check examples/maya-package.md --level intermediate
```

## What to notice

- **One 10X candidate out of ten tasks.** The weekly status report: frequent, templated, checkable against the tracker, reviewed before sending.
- **A gate overrides a good score.** Invoice reconciliation scores 68 and is kept human because it uses client billing data with no approved tool.
- **A gate lowers a result.** Pricing a new retainer scores 61, which is in the Build band, and is lowered to Assist because each price is a fresh numerical judgment.
- **The biggest block of time is not the best opportunity.** Client email takes the most hours and scores 56, because replies vary, go straight to clients and depend on the relationship.
- **Her own ratings ran high.** Maya rated herself above the observed score in five of six areas. Only the observed scores count.

![The level comes from the work. Self-rating never counts.](../docs/assets/figures/png/SG05_placement.png)

- **The level limits the plan.** Her top task scores Automate, and her Intermediate package treats it as a Project she runs and reviews. Full automation is listed as a reason to level up.
