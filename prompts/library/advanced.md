# Advanced prompt library

For people ready to use skills, connectors and scheduled tasks. Product features change, so verify specifics in your tool's documentation before relying on them.

## 1. Capture a procedure before turning it into a skill

```text
I want to turn a task I do repeatedly into a skill. Interview me about [task] until you could do it yourself.

Ask about: what triggers the task, the inputs and where they live, each step in order, the checks I run, what good output looks like, common mistakes, and what I never do.

Then write it up as: when to use this, inputs, steps, checks, output format, and things to avoid. Under 400 words. Flag any step that needs exact arithmetic or validation, because those should be scripts.
```

## 2. Write test cases first

```text
Before we write the skill for [task], write three test cases:
1. A normal request, phrased the way I would really ask
2. An edge case (missing input, unusual size, conflicting instruction)
3. A request that sounds similar but should NOT trigger this skill

For each give the request text, the files or inputs needed, and what a correct result must contain. I will run all three without the skill first to get a baseline.
```

## 3. Draft the skill

```text
Using the procedure and test cases above, draft a skill.

Main file: a name in lowercase with hyphens, and a description under 1000 characters that says what the skill does and when to use it, using the words I use when I ask for this task. Then short instructions: when to use, steps, checks, output format. Keep the main file under 150 lines.

Put detail (style rules, examples, edge cases) into separate reference files and say when to read each. Propose a script only where a step must be exact.

Show me the folder layout and each file.
```

## 4. Fix a skill that does not trigger

```text
My skill's description is: [paste].
These are things I actually typed that should have used it and did not: [paste three].

Rewrite the description so it would trigger on those, without triggering on: [paste one or two unrelated requests]. Explain what was missing.
```

## 5. Inventory from a connected app, metadata first

```text
Using my connected [files or calendar], and reading names, dates and recurrence only, not contents:

List the recurring items from the last 90 days. Group items whose names differ only by date or number. For each group give the count, the rough cadence and the most recent date.

Do not open any item. Tell me which groups look like recurring work products, and ask before reading the contents of any single one.
```

## 6. Scheduled draft specification

```text
Write a specification for a scheduled task that prepares my [weekly report] draft.

Include: when it runs, exactly what it reads, what it produces and where it puts it, the checks it runs before finishing, what it writes when an input is missing, and one dated log line it writes every run so I can confirm it ran.

Hard rule: it produces a draft only. It never sends, publishes or deletes. I review every output for the first 30 days.
```

## 7. Weekly run check

```text
Check my scheduled task [name] for the last seven days. For each expected run tell me whether it ran, whether inputs were complete, and whether the output looks like the previous ones in length and structure. Flag anything that ran but produced something empty or unusually short. If you cannot confirm a run, say so. Do not assume it worked.
```

## 8. Context file from lessons

```text
Here is my current context file: [paste]. Here are mistakes from the last month: [list].

For each mistake that happened twice or more, propose one line to add, with today's date. Then find lines in the file that are vague, duplicated or no longer true, and propose removing or tightening them. Keep the file under 200 lines.
```

## 9. Connector permission review

```text
List every app I have connected and what each connection can do: read, write, send, delete. For each, tell me which of my current workflows uses it. Recommend disconnecting anything unused, and narrowing anything broader than its workflow needs.
```

## 10. Measure before and after

```text
Here is my baseline for [task]: [minutes per run, from my log]. Here are the last [n] runs since I started using [skill or Project]: [minutes each].

Give me the average before and after, the range, and whether the difference is large enough to trust with this few runs. Include review time. Tell me what else I should measure, such as rework or errors caught.
```

## Moving up

You are ready for the Expert library when one skill passes its three test cases and triggers reliably, and one scheduled task has run for 30 days with no silent failure.
