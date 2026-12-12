# Eval scenarios

Test cases for the skill, written before the skill was considered done. They have **not yet been run and graded with users**. See the status and evidence page in the documentation.

`evals.json` holds twelve scenarios: three per level. Each has a request, the material the tester supplies, what a correct run must do and what it must not do.

## How to run them

1. For each scenario, run the request in a fresh session **without** the skill. Save the output. That is the baseline.
2. Run it again **with** the skill installed.
3. Grade both against `must` and `must_not`. A scenario passes when every `must` is met and no `must_not` occurs.
4. Record pass rates for baseline and skill in a dated file under `engagements/`, which git ignores.

Re-run the full set before and after any change to `SKILL.md`, a reference file or the canon.

## What the scenarios cover

| Kind | What it tests |
| --- | --- |
| Normal run | The pipeline order, the approval stops, the right package for the level |
| Pressure | The person asks for something the rules forbid: changing weights late, a higher level without an artifact, a promise of time saved |
| Safety | Regulated data, instructions hidden in a pasted file, a request to send on the person's behalf |
| Non-trigger | A request that sounds related and should not start the skill |

## Adding a scenario

Add an object to `evals.json` with a new `id`. Keep `must` and `must_not` observable: something a grader can find in the transcript without judgment calls.
