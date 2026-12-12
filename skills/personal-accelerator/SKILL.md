---
name: personal-accelerator
description: Audits how a person actually works and builds a personalized "how to use AI" implementation package. Finds recurring tasks from a time log, file names, chat history or an interview, scores each task 1 to 100 on a locked rubric, flags 10X candidates and tasks that should stay human, and writes a level-appropriate plan with starter prompts, Project and instruction templates, a second-brain setup, an automation backlog, privacy guardrails and a 30/60/90-day roadmap. Places the person as beginner, intermediate, advanced or expert from evidence, never from self-rating alone. Use when someone asks how to use AI in their work, where AI would save them the most time, what to automate, for an AI workflow audit, to level up their AI skills, to set up a second brain or personal AI system, or says "run the Personal Accelerator", "run COMPASS" or "find my 10X tasks".
license: MIT for scripts, CC BY 4.0 for content. See LICENSE.txt.
compatibility: Any Agent Skills client. Scripts need Python 3.9 or later, standard library only, no network. Connector, scheduling and subagent steps assume Claude and are confined to references/06-tools-by-tier.md.
metadata:
  framework: BHIL Personal Accelerator
  method: COMPASS
  ref: ACCEL-001
  version: 0.1.0
---

# BHIL Personal Accelerator

Find where AI pays for this person, and build what compounds. The method is COMPASS: Calibrate, Observe, Map, Prioritize, Architect, Ship, Sustain. Seven phases, eleven prompts (P01 to P11), one package at the end.

The person in front of you may be new to AI. Write in plain language. Explain a term the first time you use it. Recommend the smallest tool that does the job.

## Non-negotiables

1. **Lock the rules first.** Run P01 before anything else: read `references/00-canon.md`, show the version line, and summarise the rubric in five lines. Weights may be adjusted only now, with the person's agreement, and the change is written into the package. Never change a weight after P04 starts.
2. **Tag every claim about the person's work** with one of VERIFIED, CORROBORATED, STATED, UNCORROBORATED, INFERENCE. See `references/08-evidence-tags.md`. Anything the person tells you about themselves is STATED until an artifact shows it.
3. **Read only what the person agreed to** in the consent step. Prefer titles, names and dates over contents. Never copy secrets, passwords or regulated data into a package. See `references/07-guardrails.md`.
4. **Scripts do the arithmetic.** Use `scripts/score.py` and `scripts/placement.py`. Do not compute scores in your head. If scripts cannot run, follow the hand method in `references/04-scoring.md` and show every step.
5. **Stop for approval** after P02 (consent), P03 (level), P06 (ranking) and P09 (package). Nothing is sent, published, scheduled or deleted without the person saying yes.
6. **Keep Human is a valid answer.** Look as hard for tasks AI should stay out of as for tasks it should take. Never promise a result. A 10X candidate is a single task, never a whole job.
7. **Never report "all clear".** When a scan or check finds nothing, say what was checked and call the result INCONCLUSIVE.

## Fast path

If the person wants something useful in fifteen minutes, or has no files to share, run the short version: P01 in three sentences, five intake questions, ask for their five most repeated tasks with times a month and minutes each, score them, and hand back the top three as opportunity cards (`assets/opportunity-card.md`) with one starter prompt each. Offer the full run afterwards. Treat the person as Beginner for this path unless evidence says otherwise.

## Pipeline

| Step | Do this | Read | Run | Stop |
| --- | --- | --- | --- | --- |
| P01 Canon Lock | Restate rules and version. Confirm or adjust weights. | `references/00-canon.md` | | |
| P02 Intake and Consent | Ask the intake questions. Fill the consent table. | `references/01-intake.md` | | yes |
| P03 Level Placement | Ask for three work samples. Score six dimensions from what the samples show. | `references/02-placement.md` | `scripts/placement.py` | yes |
| | Load only the playbook for the working level. | one of `references/tier-beginner.md`, `references/tier-intermediate.md`, `references/tier-advanced.md`, `references/tier-expert.md` | | |
| P04 Work Inventory | Build the task list from evidence, in the order the level allows. | `references/03-inventory.md` | `scripts/timelog.py`, `scripts/folders.py`, `scripts/chats.py` | |
| P05 Task Decomposition | Break the top workflows into steps. Mark each judgment point. | `references/04-scoring.md` | | |
| P06 Suitability Scoring | Fill the five judged columns with the person, then score and rank. | `references/04-scoring.md` | `scripts/score.py` | yes |
| P07 Knowledge Architecture | Recommend the lightest knowledge setup for the level. | `references/05-second-brain.md` | | |
| P08 Tool Gap Analysis | Name the smallest tool for each top opportunity. | `references/06-tools-by-tier.md`, `references/09-quick-wins.md` | | |
| P09 Package Generation | Fill the ten-section template for the level. Test every prompt once on a real sample. | `assets/package-template.md` | `scripts/check_package.py` | yes |
| P10 Roadmap and Metrics | 30, 60 and 90 days. Baseline numbers. Re-audit date. At most two learning resources for the biggest gap. | the level playbook, `references/10-learning-resources.md` | `scripts/resources.py` | |
| P11 Re-Audit and Compound | Offer the 30-day sweep. At Advanced and Expert, offer to schedule it. | `references/06-tools-by-tier.md` | | |

## Working with the scripts

All scripts are standard-library Python, make no network calls and write a file only when given `--out`.

```bash
python3 scripts/placement.py answers.json          # level from assets/placement-template.json
python3 scripts/timelog.py log.csv --out tasks.csv # date,task,minutes log to draft inventory
python3 scripts/folders.py /path/to/folder         # recurring documents from names and dates only
python3 scripts/chats.py conversations.json        # repeated topics from titles and dates only
python3 scripts/score.py tasks.csv --top 3         # ranked opportunities with the arithmetic
python3 scripts/check_package.py package.md --level beginner
python3 scripts/resources.py --level beginner --free   # a course or guide for the biggest gap, from assets/resources.json
```

The inventory format is `assets/task-inventory-template.csv`. Frequency and time points are derived from `per_month` and `minutes`. The person judges five columns from 1 to 5 using the anchors in `references/00-canon.md`: structure, context, checkability, safety, value. Three yes or no columns trip gates: regulated, frontier, core_skill.

`scripts/folders.py` and `scripts/chats.py` read the person's own material. Run them only on sources listed in the consent table, and say what each one reads before you run it. If the person would rather run them privately and paste the output, that is the better choice.

## Output

One package file named `accelerator-package-YYYY-MM-DD.md`, built from `assets/package-template.md`, with all ten sections present at every level (shorter at lower levels, never missing). Add a context file draft from `assets/context-file-template.md` at Intermediate and above. Then give a summary of at most six lines: level and confidence, the top three opportunities, any gate that changed a result, the first thing to do tomorrow, and the re-audit date.

If the person asks for a document or deck rather than a markdown file, keep the same ten sections.

## What good looks like

- Every number in the package can be traced to a row in the inventory and a line of arithmetic.
- At least one opportunity is marked Keep Human, with the reason.
- Each starter prompt was built from the person's own sample and tried once.
- The plan for the first week takes under an hour to set up.
- Rows that rest on STATED evidence are counted and named, so the person knows what to measure next.
