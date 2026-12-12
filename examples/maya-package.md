# AI Implementation Package: Maya (synthetic example)

Prepared 2026-11-02 with the BHIL Personal Accelerator. Rules: BHIL Personal Accelerator canon ACCEL-001 v0.1.0 (DRAFT).

Maya is an invented person: an operations manager at a twelve-person design studio. Her log, her tasks and her answers were written for this example. The numbers below were produced by the tools in this repository from the files in `examples/`.

**In one paragraph:** You are at the Intermediate level with High confidence. The best place to start is your weekly client status report, which is your one 10X candidate, by giving it a Project of its own this week. Keep your team one-to-ones and invoice reconciliation human. Tomorrow, write your About note. It takes fifteen minutes.

How to read the tags: VERIFIED means seen in your own files or logs. CORROBORATED means two sources agree. STATED means you told me and it was not checked. UNCORROBORATED means one weak hint. INFERENCE means my estimate.

## 1. Personal AI Profile

- Maturity index: 30 of 100
- Level: Intermediate. Confidence: High (4 of 6 dimensions rest on checked evidence)
- Biggest strength: Discernment. You caught a wrong client name in a draft and fixed it before it went out.
- Biggest gap: Systems. You pasted the same background paragraph at the top of five chats.
- Why this matters to you: "I would spend the time with the two new project leads instead of behind a screen on Fridays." (STATED)

| Dimension | Observed (0 to 4) | Your own rating | Evidence | What I saw |
| --- | --- | --- | --- | --- |
| Delegation | 1 | 3 | STATED | You use AI for reports and notes. No written list of what goes to AI and what does not. |
| Description | 2 | 3 | VERIFIED | Your status report prompt gives role, context and format. No saved prompts yet. |
| Discernment | 2 | 2 | VERIFIED | Corrected draft with a wrong client name. No checklist. |
| Diligence | 1 | 2 | STATED | You avoid client billing data. You have not read the studio policy. |
| Systems | 1 | 2 | VERIFIED | Same background pasted into five chats. No Projects. |
| Automation and building | 0 | 1 | CORROBORATED | No connectors or scheduled tasks in settings, and none in the log. |

Your own ratings ran higher than what the samples showed in five of six areas. That is common and it is why only the observed column counts.

## 2. Workflow Map

### Weekly client status report (4.3 a month x 55 minutes, VERIFIED)

1. Pull task status and hours from the project tracker (Gather)
2. Copy the numbers into last week's document (Transform)
3. Write the summary and next steps for each client (Draft)
4. Check totals against the tracker (Check)
5. Decide what to flag as a risk (Decide, judgment point)
6. Send to the client leads (Send)

About 40 of the 55 minutes sit in steps 1 to 4. INFERENCE from your description.

### Meeting notes and action items (13 a month x 20 minutes, VERIFIED)

1. Open the call transcript (Gather)
2. Pull out decisions and actions (Transform)
3. Assign owners and dates where they were not stated (Decide, judgment point)
4. Post to the project channel (Send)

### Project scoping proposal (3.3 a month x 150 minutes, VERIFIED)

1. Read the client brief and past similar projects (Gather)
2. Estimate effort and choose the team (Decide, judgment point)
3. Draft scope, timeline and assumptions (Draft)
4. Price it (Decide, judgment point)
5. Review with the studio director (Relate, judgment point)

Scoping is the expertise clients pay the studio for, so gate G3 keeps this at Build.

### Client email replies (21.7 a month x 38 minutes, VERIFIED)

1. Read and sort the inbox (Gather)
2. Decide what each client needs (Decide, judgment point)
3. Draft replies (Draft)
4. Adjust tone for the relationship (Relate, judgment point)
5. Send (Send)

### Freelancer scheduling (4.3 a month x 45 minutes, VERIFIED)

1. Collect availability from three places (Gather)
2. Match people to project needs (Decide, judgment point)
3. Draft the schedule (Draft)
4. Confirm with each freelancer (Relate)

## 3. Ranked Opportunity List

| # | Task | Score | Disposition | Gates | Hours a year now | Hours back (INFERENCE) | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Weekly client status report | 81 | Automate (10X candidate) | none | 47 | 43 | VERIFIED |
| 2 | Meeting notes and action items | 78 | Build a reusable tool | none | 52 | 31 | VERIFIED |
| 3 | Quarterly board summary | 71 | Build a reusable tool | none | 16 | 10 | STATED |
| 4 | Project scoping proposal | 65 | Build a reusable tool | none | 99 | 59 | VERIFIED |
| 5 | Pricing a new retainer | 61 | Assist | G2 | 9 | 3 | STATED |
| 6 | Client email replies | 56 | Assist | none | 165 | 49 | VERIFIED |
| 7 | Freelancer scheduling | 54 | Assist | none | 39 | 12 | VERIFIED |
| 8 | Hiring interview debrief | 48 | Assist | none | 26 | 8 | UNCORROBORATED |
| 9 | Invoice reconciliation | 68 | Keep human | G1 | 26 | 0 | UNCORROBORATED |
| 10 | Team one-to-ones | 38 | Keep human | none | 26 | 0 | VERIFIED |

- Start here: the weekly client status report. It scores highest, the numbers are measured, a mistake is easy to spot against the tracker, and someone reviews it before it leaves.
- At your level, treat the status report as Build: a Project you run and review. Full automation needs a connector and a scheduled task, which arrive at the Advanced level. Until then expect roughly 28 of the 43 hours. INFERENCE.
- Keep human: team one-to-ones, because listening is the work. Invoice reconciliation, because it uses client billing data and the studio has no approved place to process that (gate G1).
- Held back: pricing a new retainer scored 61 and was lowered to Assist by gate G2, because each price is a fresh numerical judgment.
- Rows resting on unchecked evidence: 4 of 10. Measure these first: quarterly board summary, pricing a new retainer, hiring interview debrief, invoice reconciliation.

The full arithmetic for every row is in `maya-opportunities.md`. The top row as an example:

- **Weekly client status report**: Frequency 4 x15 = 11.25; Time per occurrence 3 x15 = 7.5; Structure 5 x15 = 15; Context available 5 x10 = 10; Checkability 5 x15 = 15; Safety and reversibility 4 x15 = 11.25; Value 4 x15 = 11.25; total 81.25, score 81.

## 4. Starter Prompt Library

Each prompt was built from your own example and tried once.

### Status report draft (for: weekly client status report)

```text
Act as an operations manager at a small design studio writing to client leads who want facts first.

Here is last week's report, which was good: [paste].
Here is this week's export from the project tracker: [paste].

Write this week's report in the same structure and length. Use only numbers from the export. Where something is missing write [MISSING: what you need]. List anything that slipped by more than two days under "Risks to discuss" and leave the wording of each risk for me.
```

Check before using the result: hours and dates against the tracker, each client name, each [MISSING] marker.

### Meeting follow-up (for: meeting notes and action items)

```text
Here is the transcript of a project call: [paste].

Give me decisions made, actions with owner and date, open questions, and a three-sentence summary. If an owner or date was not said, write "not stated". Do not invent anything.
```

Check before using the result: each owner and date. You assign the ones marked "not stated".

### Second reader for client replies (for: client email replies)

```text
I am about to send this reply to a client who is [relationship and mood]: [paste draft].

Read it as that client. What is unclear, what is missing, what might land badly? Do not rewrite it.
```

Check before using the result: you are still the author. Change only what you agree with.

### Scoping first pass (for: project scoping proposal)

```text
Here is a new client brief: [paste, with the client name removed]. Here are two past scopes for similar work: [paste].

List what is the same, what is different, the questions I should ask the client, and the assumptions I would need to state. Do not estimate effort or price. I do that.
```

Check before using the result: that no estimate crept in.

### Scheduling options (for: freelancer scheduling)

```text
Here is who is available and when: [paste]. Here is what each project needs next week: [paste].

Give me two possible schedules and say what each one trades off. I choose.
```

Check before using the result: availability against the source. People change their minds.

## 5. Project and Instruction Templates

### Project: Weekly client status report

- Produces: the Friday status report for client leads
- Add these files: your About note, the last three reports you were happy with, the report template
- Instruction text:

```text
This Project produces the weekly client status report for a design studio's client leads. Follow the structure, length and tone of the example reports. Before starting, ask for this week's tracker export and anything unusual about the week. Use only numbers from the export. Mark gaps as [MISSING: what you need]. List slips of more than two days under "Risks to discuss" without wording them. Before showing a draft, check that hours add up to the export total.
```

- First real task to run in it: Friday 2026-11-06 report

### Project: Meeting follow-ups

- Produces: decisions, actions and a short summary after each project call
- Add these files: your About note, two past follow-ups, the list of team members and roles
- Instruction text:

```text
This Project turns a call transcript into a follow-up: decisions, actions with owner and date, open questions, three-sentence summary. Use team names from the roster file. Write "not stated" where an owner or date was not said. Never invent an action.
```

- First real task to run in it: the next project call

### Custom instructions

```text
I am an operations manager at a small design studio.
Keep answers short. Plain words. No bullet points unless I ask.
Use only the information I give you. Mark gaps instead of filling them.
Never estimate effort or price for me.
Tell me what you could not check.
Ask one question before starting if the request is unclear.
```

## 6. Second Brain Recommendation

- Your setup at this level: one Project per top workflow, each with your About note, a few strong examples and a short instruction, plus four folders for files (Projects, Areas, Resources, Archive).
- First action: write the About note. Fifteen minutes.
- Upkeep habit: ten minutes on the first Monday of each month. Remove stale files from each Project and replace an example when you have a better one.
- Stop doing: pasting the background paragraph into new chats. If you are about to paste it, the task belongs in a Project.
- Warning sign observed: same background pasted into five chats (VERIFIED).
- Where you are heading next: a context file the assistant reads automatically, and a connection to the project tracker so the numbers are read live.

## 7. Skill and Automation Backlog

These are reasons to level up. No build steps yet.

| Order | Item | For task | Tool | Setup time | Blocker | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Scheduled Friday draft | Weekly client status report | Connector to the tracker, scheduled task | 1 hour | Advanced level, tracker connection | Later |
| 2 | Follow-up skill | Meeting notes and action items | Skill | 2 hours | Advanced level | Later |
| 3 | Board summary template | Quarterly board summary | Project | 45 minutes | Measure the task first, it is STATED | After day 30 |

## 8. Guardrails and Privacy Checklist

- Never share: client billing data, freelancer day rates, anything from personnel files
- Policy that applies: the studio has an AI policy you have not read yet (STATED). Reading it is in week one.
- Data classes in your work: internal (schedules, status reports), confidential (client briefs, scopes), regulated (client billing data)
- Tasks held back by a gate: invoice reconciliation (G1, needs an approved tool), pricing a new retainer (G2, stays your judgment)
- [ ] I check numbers, names and dates against a source
- [ ] I read before anything is sent
- [ ] I use a private chat for one-offs I do not want remembered
- [ ] I remove client names from briefs before pasting them

## 9. Metrics

| Measure | Baseline | Target | How to measure | Evidence |
| --- | --- | --- | --- | --- |
| Minutes on the weekly status report | 55 | 25 | Time log | VERIFIED |
| Minutes on each meeting follow-up | 20 | 8 | Time log | VERIFIED |
| Times each Project was used | 0 | 8 each in 30 days | Tally | VERIFIED |
| AI errors caught | 1 | at least 2 more | Note each one | VERIFIED |
| Hours on the quarterly board summary | 4 | measure first | Time log next quarter | STATED |

## 10. Roadmap and Re-Audit Date

| When | Do | Takes |
| --- | --- | --- |
| Tomorrow | Write the About note | 15 minutes |
| Week 1 | Set up the status report Project. Run Friday's report in it. Read the studio AI policy. | 50 minutes |
| Week 2 | Set up the meeting follow-up Project. Write a five-line checking list for the status report. | 45 minutes |
| Weeks 3 to 4 | Use both Projects every time. Keep the time log going. Add custom instructions. | 15 minutes |
| Days 31 to 60 | Add the board summary Project if the first two are in weekly use. Move files into four folders. Write your delegation list. | 2 hours |

Re-audit date: 2026-12-02. Bring your time log and your tally. At the re-audit we compare against the baseline, retire what was not used, and turn one lesson into a prompt, a rule or a check.

You move up a level when: two Projects have been used weekly for 30 days, your custom instructions have been revised at least once, and your index reaches 51.
