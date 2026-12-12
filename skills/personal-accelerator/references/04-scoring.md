# P05 and P06: Decomposition and Scoring

## Contents

- P05 Task Decomposition
- P06 Judging the five columns
- Running the score
- Scoring by hand
- Reading the result
- The red-team pass
- Presenting the ranking

## P05 Task Decomposition

Take the workflows that look largest by hours a year (per_month x 12 x minutes / 60). Decompose up to 3 at Beginner, 5 at Intermediate, 10 at Advanced and 15 at Expert.

For each workflow write the steps in order, and label each step:

| Label | Meaning | Typical AI role |
| --- | --- | --- |
| Gather | Collect inputs from files, mail, people | Strong, if the inputs are readable |
| Transform | Reshape, summarise, format, translate | Strong |
| Draft | Produce a first version | Strong, needs review |
| Check | Compare against a source, rule or total | Strong for rule checks, weak for judgment |
| Decide | Choose, prioritise, approve | Human. AI may lay out options. |
| Relate | Talk to a person, read the room | Human |
| Send | Deliver, publish, commit | Human approves |

Mark every Decide and Relate step as a **judgment point**. A workflow with judgment points is still a good candidate when the steps around them are Gather, Transform and Draft. That is where the time usually sits.

If one step of a workflow is very different from the rest (a 3-hour report where 2.5 hours is gathering numbers), split it into its own inventory row. Score the gatherable part separately from the judgment part.

## P06 Judging the five columns

Frequency and time come from the numbers. The person judges five things, with you, using the anchors in `references/00-canon.md`. Ask one plain question per column:

| Column | Ask |
| --- | --- |
| structure | "If I looked at the last five of these side by side, how alike would they be?" |
| context | "Where is everything needed to do this? Could a new colleague find it without asking you?" |
| checkability | "If it came back with a mistake in it, how would you know, and how long would that take?" |
| safety | "What is the worst thing that happens if a wrong one goes out? Who sees it before it leaves?" |
| value | "If this were done twice as well, who would notice?" |

And three yes or no questions that trip gates:

| Column | Ask |
| --- | --- |
| regulated | "Does this touch health, personal, financial or client-confidential data, with no approved tool to process it?" |
| frontier | "Does this need a fresh numerical judgment, facts you cannot look up, or subtle reasoning about cause and effect?" |
| core_skill | "Is this the expertise people come to you for?" |

Score what is true today, not what could be true after a cleanup. If context would be 5 after an afternoon of tidying, score it as it is and note the cleanup as a setup task.

When the person hesitates between two numbers, take the lower one. Scores that are too generous produce automations that fail in week two.

## Running the score

```bash
python3 scripts/score.py tasks.csv
python3 scripts/score.py tasks.csv --top 3      # Beginner
python3 scripts/score.py tasks.csv --out opportunities.md
```

The report contains the ranked table, a summary, one line of arithmetic per task, and every gate that changed a result. Rows with blanks are listed as not scored. They are never guessed.

## Scoring by hand

If scripts cannot run, show this working for each task:

1. Frequency points from per_month: under 0.25 is 1, under 1 is 2, under 4 is 3, under 12 is 4, otherwise 5.
2. Time points from minutes: under 10 is 1, under 30 is 2, up to 60 is 3, up to 180 is 4, otherwise 5.
3. For each of the seven dimensions: weight x (points - 1) / 4. Weights are 15 each, except context at 10.
4. Add the seven results. Round half up. Floor at 1.
5. Band: 80 to 100 Automate, 60 to 79 Build, 40 to 59 Assist, 1 to 39 Keep human.
6. Apply gates. Each gate can only lower the result: G1 regulated to Keep human, G2 frontier to Assist, G3 core skill to Build, G4 checkability of 2 or less to Assist, G5 safety of 1 to Assist.

Worked example: weekly report, 4.3 a month, 55 minutes, structure 5, context 5, checkability 5, safety 4, value 4. Frequency 4 gives 11.25. Time 3 gives 7.5. Structure 15. Context 10. Checkability 15. Safety 11.25. Value 11.25. Total 81.25, score 81, Automate, no gate. A 10X candidate.

## Reading the result

| Disposition | What the person does next |
| --- | --- |
| Automate | Hands the whole task to a skill, scheduled task or workflow, and reviews the output. Only offered at the level that has the tools. Below that level, treat it as Build and note it as the reason to level up. |
| Build | Makes a reusable prompt, Project or skill. Runs it and reviews it each time. |
| Assist | Uses AI inside the task for drafts, options and checks. Does the task. |
| Keep human | Leaves it. Revisit next quarter. |

"Hours back" multiplies today's hours by an assumed share of time saved (Automate keeps 10 percent, Build 40, Assist 70). It is always INFERENCE. Present it as a planning number and put "measure for 30 days" in the roadmap.

Order of work is not the same as order of score. Start with the highest-scoring task that is also VERIFIED, low risk, and possible with the tools the person already has. An early win that works matters more than the biggest number.

## The red-team pass

Before showing the ranking, try to knock down the top five. For each, ask:

- Is the frequency measured or remembered?
- Would the person really notice a wrong output? What would a subtle error look like?
- Is the context score true today, or after a cleanup that has not happened?
- Is there a judgment point hidden inside a step labelled Draft?
- Would a careful colleague object to this going to AI? Why?

Lower any score that does not survive, and say what you changed. At Expert, give this pass to a separate subagent that has not seen the scoring conversation.

## Presenting the ranking

Show the table, then say three things in plain words: the best place to start and why, the task that was held back by a gate and why, and how many rows rest on unchecked evidence. Ask: "Does this ranking match your sense of your work? What looks wrong?" Stop until the person answers. Adjust inputs if they correct a fact. Do not adjust weights.
