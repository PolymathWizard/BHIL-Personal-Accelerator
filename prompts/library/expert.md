# Expert prompt library

For people who build and maintain agents, skills, hooks and plugins. These assume a coding agent with subagents and file access. Translate the specifics to your tooling.

## 1. Portfolio audit

```text
Audit my AI setup. Read structure before contents: list every skill, agent definition, hook, plugin, scheduled task and context file under [paths].

For each, report: purpose in one line, last modified, whether it has tests, and anything it overlaps with. Then give me three lists: retire (unused or superseded), merge (overlapping), and keep. Estimate monthly upkeep for the keep list.

Read-only. Change nothing.
```

## 2. Inventory scout brief

```text
You are the inventory scout. Tools: read-only. You may list files, read names, dates and frontmatter, and run the three scan scripts. You may not write, send or open document bodies.

Build a task inventory from [approved sources]: one row per recurring output with times a month, an evidence tag, and what the count rests on. Return a table only. Do not include file contents or personal data in your reply.
```

## 3. Independent red team

Run in a fresh context that has not seen the scoring conversation.

```text
You are reviewing a ranked list of tasks proposed for AI automation. You did not produce it. Your job is to find scores that are too generous.

Here are the rules and the top five rows with their inputs: [paste].

For each row: is the frequency measured or remembered? Could a subtle error go unnoticed? Is the context score true today? Is a judgment step hidden inside a drafting step? What would a careful practitioner in this field object to?

Return, per row: hold or lower, the dimension you would change, the new points, and one sentence of reasoning. If you find nothing to change, say what you examined. Do not approve anything.
```

## 4. Reviewer agent definition

```text
Write an agent definition for an independent reviewer of [work product].

Tools: read-only. It receives the acceptance criteria and the output, never the conversation that produced the output. It returns findings as a list with severity, location and evidence, and a verdict of pass with findings, or fail. It cannot edit the work.

Include the criteria checklist and three examples of findings at different severities.
```

## 5. Guardrail hook

```text
Write a pre-action hook that blocks any tool call that sends a message, publishes, pushes, or deletes, unless an approval flag for that specific action is present. Default deny. Log every blocked attempt with a timestamp and the tool name.

Then write the test: a request that tries each blocked action and confirms it was stopped. Tell me which parts I must verify against my tool's current hook documentation.
```

## 6. Single-agent baseline

```text
I run [task] with a multi-agent setup. Design a fair comparison against one agent doing the same task: the same inputs, the same acceptance criteria, at least five runs each. Measure quality against the criteria, elapsed time and cost. Tell me what result would justify keeping the multi-agent version, and what result means I should simplify.
```

## 7. Canonical source and drift check

```text
These rules appear in more than one file: [paste or list paths].

Propose one canonical file that holds them, and show how each other file should import or be generated from it. Write a small standard-library script that fails when a generated file differs from what the source would produce.
```

## 8. Knowledge base ingest

```text
Ingest [source] into my knowledge base following the schema file.

Do not edit the raw source. Create or update the notes it touches. Link each new claim to the raw file. Update the index and add a dated line to the change log listing every note you changed. If the source contradicts an existing note, do not overwrite: record both and flag it.
```

## 9. Knowledge base lint

Schedule weekly.

```text
Lint my knowledge base. Find: notes that contradict each other, claims older than [n] days marked as current, notes with no inbound links, links that point nowhere, and notes with no source.

Return a report grouped by type with file names. Propose fixes. Apply nothing until I approve.
```

## 10. The compounding step

Run at the end of each month.

```text
Here is what went wrong or was slow this month: [list], and my change log: [paste].

Pick the one lesson with the widest effect. Turn it into a lasting artifact: a rule in the context file, a check in a skill, a hook, or a new test case. Write the exact change, the test that proves it works, and the change log entry with today's date and the mistake that prompted it.

One lesson only. List the others as candidates for next month.
```

## 11. Eval set for a skill

```text
Build an eval set for my skill [name]: ten cases covering normal use, edge cases and non-triggers. For each: the input, what a correct output must and must not contain, and how to grade it without reading the whole output by eye where possible.

Run the set against the current skill and against no skill. Report the pass rate for each. I will re-run this before and after every change.
```

## Staying sharp

Score your own build time in your task inventory. If maintaining the setup takes more hours than it returns, the best opportunity on your list is retiring something.
