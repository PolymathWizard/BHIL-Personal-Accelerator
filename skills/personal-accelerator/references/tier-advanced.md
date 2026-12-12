# Level playbook: Advanced

Index 51 to 75, or a Low-confidence Expert. The person runs Projects, keeps custom instructions and has an app or two connected. The aim of this package is work that starts without them: one skill that triggers reliably and one scheduled task running clean for 30 days, inside 90 days.

## How to run the session

- Plan for two sittings: Calibrate through Prioritize, then Architect and Ship.
- Sources with consent: everything from Intermediate, plus connected apps. Metadata first: file names, calendar recurrences, mail subjects and counts. Contents only for items the person names.
- Before using a connector, say what you are about to look at and why.
- Decompose the top ten workflows. Score everything. Present up to fifteen.
- Run the red-team pass on the top five before showing the ranking.

## What to build

| Package section | Advanced version |
| --- | --- |
| 1. Personal AI Profile | Full table, plus a note on any self-automation flag |
| 2. Workflow Map | Top ten workflows, steps labelled, judgment points and data classes marked |
| 3. Ranked Opportunity List | Up to fifteen rows, with the red-team changes listed |
| 4. Starter Prompt Library | One tested prompt per Assist task. Build and Automate tasks move to sections 5 and 7 |
| 5. Project and Instruction Templates | Reviewed Projects: keep, merge or retire. Updated custom instructions |
| 6. Second Brain Recommendation | A full context file draft. Connected sources replace pasted copies. Monthly review |
| 7. Skill and Automation Backlog | Sequenced by score divided by setup effort. Two or three skills drafted in full. One scheduled task specified |
| 8. Guardrails and Privacy Checklist | Connector permissions table, drafts-only rule, weekly run check, incident steps |
| 9. Metrics | A metrics sheet: baseline, target and measured value per task, plus reuse and failure counts |
| 10. Roadmap and Re-Audit Date | 30, 60 and 90 days, with the re-audit offered as a scheduled task |

## Skill draft pattern

For each of the top two or three Build or Automate results, write a draft the person can install:

1. **Name and description.** The description says what the skill does and when to use it, in the words the person uses when they ask for the task.
2. **Main file.** Short: when to use, the steps, the checks, the output format. Detail goes into reference files.
3. **Reference files.** Style guide, examples, rules. One level deep.
4. **Scripts.** Only for things that must be exact: arithmetic, validation, file conversion.
5. **Three test cases.** Written before the instructions are finished: a normal request, an edge case, and a request that should not trigger the skill.
6. **A baseline.** Run the three cases without the skill first, so the improvement is measured.

## Scheduled task specification

One task, chosen from the Automate results with VERIFIED evidence and a safety score of 4 or 5. Specify:

| Field | Content |
| --- | --- |
| Trigger | Day and time, set before the person normally starts the work |
| Reads | The named sources, with narrowest permission |
| Produces | A draft, in a named place. Never a sent message or a published page |
| Checks | What the task verifies before finishing, and what it says when inputs are missing |
| Failure | What a silent failure would look like, and the weekly check that would catch it |
| Owner | The person. They review every output for the first 30 days |

## The 30, 60 and 90-day plan

| When | Do |
| --- | --- |
| Days 1 to 30 | Install the first skill. Run the three test cases. Use it on every real instance. Adopt the context file. Narrow connector permissions. |
| Day 30 | Re-audit sweep. Retire unused Projects. Add one rule to the context file from a real mistake. |
| Days 31 to 60 | Second skill. Start the scheduled draft. Check weekly that it ran. |
| Days 61 to 90 | Third skill if the first two are in use. Measure hours against baseline. Upgrade INFERENCE rows to VERIFIED or revise them. |
| Day 90 | Re-place the level. |

## What this level deliberately leaves out

- No unattended action that sends, publishes or deletes.
- No custom code beyond small skill scripts.
- No multi-agent builds. One skill at a time has to work first.
- No more than three skills in 90 days.

## Common problems at this level

| Problem | Fix |
| --- | --- |
| A skill that never triggers | Rewrite the description in the person's own request words. Test with three phrasings. |
| A skill that does too much | Split by output. One skill, one deliverable. |
| A scheduled task that fails quietly | Make it write a dated line to a log every run. Check the log weekly. |
| Connectors granted broad access "to be safe" | Narrow them. Broad access is the unsafe choice. |
| A context file that keeps growing | Cap at 200 lines. Move detail into files it points to. |

## Moving up

They graduate when one skill triggers reliably and passes its three test cases, one scheduled task has run 30 days with no silent failure, and the index reaches 76. The lift comes from Automation and building, and from Discernment (tests instead of reading).

## Summary to give at the end

Level and confidence, the top three opportunities, what the red-team pass changed, the first skill and its setup time, the scheduled task proposed, and the re-audit date.
