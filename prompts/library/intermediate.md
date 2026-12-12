# Intermediate prompt library

For people using Projects, custom instructions and memory. These prompts set things up once so later requests can be short.

## 1. Project instruction builder

Run inside a new Project after adding your About note and two or three good past examples.

```text
You are helping me set up this Project. Read the files I have added.

Write the instruction text for this Project. It must state:
1. What this Project produces, and for whom
2. The structure, length and tone to follow, taken from the example files
3. What to ask me before starting each time (list the inputs that change)
4. The checks to run before showing me a draft
5. What never to do (invent figures, use client names in titles, anything else you see I avoid)

Keep it under 200 words. Then tell me which of my example files is the strongest model, and whether any file is redundant.
```

## 2. Template extractor

```text
Here are three past versions of the same kind of document: [paste or attach].

1. Extract the structure they share as a fill-in template with clearly marked slots.
2. List what changes each time, as a checklist of inputs I need to gather.
3. Point out anything that differs between the three that looks accidental, so I can decide on one way.

Return the template first, then the input checklist.
```

## 3. Custom instructions draft

```text
Based on this conversation and my About note, draft custom instructions for my AI assistant. Ten lines at most. Cover: how long answers should be, tone, format preferences, things to always do, things never to do, and when to ask before acting.

Write them as direct instructions. Leave out anything that only applies to one project.
```

Revise once after two weeks. If you keep typing the same correction, it belongs here.

## 4. Run a recurring task in its Project

Short, because the Project already holds the background.

```text
New [status report] for [period].

This time's inputs: [paste].
What is different from usual: [anything].

Follow the Project instruction. Mark anything missing as [MISSING: what you need].
```

## 5. Compare against last time

```text
Here is this period's draft and last period's final version: [paste both].

Tell me what changed in substance, what is new, what disappeared, and whether anything that was promised last time is not addressed this time. Use a table.
```

## 6. Turn feedback into a rule

Use when you have corrected the same thing twice.

```text
I keep having to correct this: [describe the repeated problem, with one example].

Write one instruction line that would prevent it, specific enough to act on. Tell me whether it belongs in my custom instructions (applies everywhere) or in this Project's instruction (applies here only).
```

## 7. Weekly review

```text
Here is my task list and my calendar for next week: [paste].

Show me:
- The three outcomes that matter most
- Anything double-booked or unrealistic
- Tasks I have carried over three weeks or more, with a keep, drop or delegate question for each
- Preparation I need to do before each meeting

I decide. You lay it out.
```

## 8. Knowledge cleanup

Monthly, ten minutes per Project.

```text
List the knowledge files in this Project. For each one tell me what you use it for and whether it looks current. Recommend keep, replace or remove. Then tell me what one file, if I added it, would improve your answers here the most.
```

## 9. Research with sources I can check

```text
I need to understand [question] well enough to [decision or output].

Search for current information. Give me the answer in under 300 words, then a table of the key claims with the source for each and how confident you are. Separate what the sources say from what you are inferring. Tell me what you could not find.
```

Check before using: open at least the two sources the conclusion rests on.

## 10. My delegation list

This is the artifact that raises your Delegation score.

```text
Based on my ranked opportunity list, write my personal AI delegation list in three columns:
- AI drafts or does, I review
- AI assists, I do
- I do, AI stays out, with the reason for each

Keep it to one page. I will review it monthly.
```

## Moving up

You are ready for the Advanced library when two Projects have been in weekly use for a month, and you have revised your custom instructions at least once.
