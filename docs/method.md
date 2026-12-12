# The method: COMPASS

COMPASS is the process behind the Personal Accelerator. Seven phases, eleven prompts, four points where a person approves before anything continues. The skill, the prompt set and the tools all follow it.

![Seven phases, eleven prompts, and four stops for a person](assets/figures/png/SG01_method.png)

## Design principles

1. **Human-directed.** The assistant proposes and the person decides. Nothing is sent, published, scheduled or deleted without a yes.
2. **Rules locked before data.** Every weight, band, gate and level lives in one file, `data/canon.json`. The version line is restated at the start of each run. Weights can be adjusted only then, in the open, and never after the inventory begins.
3. **Evidence-tagged.** Every claim about a person's work carries one of [five tags](evidence-tiers.md). What a person says about themselves is STATED until an artifact shows it.
4. **Symmetric.** The method looks as hard for work AI should stay out of as for work it should take on.
5. **Smallest tool.** Each recommendation names the lightest tool that does the job, and says why the next one down is not enough.
6. **Compounding.** Every monthly cycle must leave behind one lasting artifact: a prompt, a rule or a check.
7. **Least privilege.** The assistant reads only what the consent table allows, and prefers names and dates to contents.

## The pipeline

| Prompt | Phase | Goal | Inputs | Outputs | Approval |
| --- | --- | --- | --- | --- | --- |
| P01 Canon Lock | Calibrate | Fix the rules before any data | The canon | Version line, confirmed weights | |
| P02 Intake and Consent | Calibrate | Role, goals, limits, what may be read | Twelve questions | Intake record, consent table | yes |
| P03 Level Placement | Calibrate | Place the person from artifacts | Three work samples | Maturity index, level, confidence | yes |
| P04 Work Inventory | Observe | List recurring tasks from evidence | Log, file names, chat titles, a described week | Task inventory, tagged | |
| P05 Task Decomposition | Map | Steps and judgment points | Top workflows | Workflow maps | |
| P06 Suitability Scoring | Prioritize | Score and rank | Inventory, locked rubric | Ranked opportunity list with arithmetic | yes |
| P07 Knowledge Architecture | Architect | Lightest second-brain setup | Warning signs, level | Setup recommendation, context file draft | |
| P08 Tool Gap Analysis | Architect | Smallest tool per opportunity | Ranked list, current tools | Tool table, backlog | |
| P09 Package Generation | Ship | Write the package | Everything above | Ten-section package | yes |
| P10 Roadmap and Metrics | Ship | Sequence and baseline | Package | 30, 60, 90-day plan, metrics | |
| P11 Re-Audit and Compound | Sustain | Compare, retire, codify | Package, 30 days of numbers | Delta report, one new rule | |

The canonical table, generated from the canon, is on the [prompt set](reference/prompt-set.md) page.

## Phase by phase

### Calibrate

Three prompts before any analysis. P01 exists because scoring rules chosen after seeing the data tend to drift toward whatever the analyst already believed. P02 produces a consent table that defaults every source to "no". P03 asks for three work samples (a request, what was done with the answer, something reused) and scores six dimensions from what those samples show.

Placement uses a confidence rule. When fewer than four of the six dimensions rest on something that was actually seen, confidence is Low and the package is built one level lower. Building low costs little. Building high hands someone tools they will not maintain.

![The level comes from the work. Self-rating never counts.](assets/figures/png/SG05_placement.png)

### Observe

P04 builds the inventory. Sources are used in order of evidence strength: a time log first, then file names and dates, calendar recurrences, chat titles, and last the person's description of a typical week. Three [analysis tools](analysis-tools.md) do the counting. Each row is tagged by its weakest number, so a counted frequency with a guessed duration is STATED.

### Map

P05 breaks the largest workflows into steps and labels each one: Gather, Transform, Draft, Check, Decide, Relate or Send. Decide and Relate steps are judgment points and stay with the person. The time usually sits in the steps around them.

### Prioritize

P06 scores each task on seven dimensions. Frequency and time are derived from measured numbers. The person judges five things from 1 to 5: structure, context, checkability, safety and value. Then five gates apply. See the [scoring rubric](reference/rubric.md).

![Four bands, and five gates that can only lower a result](assets/figures/png/SG03_bands-and-gates.png)

Before the ranking is shown, a red-team pass tries to knock down the top five. At the Expert level a separate agent does this without having seen the scoring conversation.

The ranking is not the order of work. The recommended starting point is the highest-scoring task that is also well evidenced, low risk and possible with tools the person already has.

### Architect

P07 recommends a knowledge setup for the level and nothing heavier: an About note for a Beginner, Projects for an Intermediate, a context file and connected sources for Advanced, a compiled knowledge base for an Expert. See [second brain](second-brain.md).

P08 walks a twelve-rung ladder of tools from a well-written request up to automated tests, and stops at the first rung that solves the problem. A rung above the person's level is recorded as a reason to level up, not recommended now.

![Twelve rungs of tooling. Stop at the first one that works.](assets/figures/png/SG09_tool-ladder.png)

### Ship

P09 fills a ten-section template. Every section appears at every level, shorter at lower levels, so the document grows with the person. Each starter prompt is tried once on a real sample before it goes in. A checker confirms the sections, the tags, the opportunity cap for the level and the re-audit date.

![One package, ten sections, sized to the level](assets/figures/png/SG10_package.png)

P10 turns the package into dated actions. The first action takes under 30 minutes and the first week under an hour of setup.

### Sustain

P11 runs after 30 days. It compares measured numbers with the baseline, replaces estimates with measurements, retires anything used fewer than three times, and turns exactly one lesson into a lasting change. The level is re-placed every 90 days.

![Every thirty days: compare, retire, and compound one lesson](assets/figures/png/SG12_re-audit-loop.png)

## The four approval points

| After | The person confirms | Why here |
| --- | --- | --- |
| P02 | What may be read | Nothing is looked at before this |
| P03 | The working level | It decides which tools and how much to recommend |
| P06 | The ranking | A wrong input is cheapest to fix now |
| P09 | The package | Before it becomes a plan |

## What each level changes

| | Beginner | Intermediate | Advanced | Expert |
| --- | --- | --- | --- | --- |
| Sources | Conversation, samples, a log | Adds file names, titles | Adds connected apps | Adds repositories and vaults |
| Workflows mapped | 3 | 5 | 10 | 15 |
| Opportunities shown | 3 | 10 | 15 | 25 |
| Tools recommended | Chat, saved prompts | Projects, instructions, memory | Skills, connectors, schedules | Agents, hooks, plugins, evals |
| Roadmap | 30 days | 60 days | 90 days | 90 days, quarterly |

Full detail is on [the four levels](reference/levels.md) page.

## Using it with a team or with clients

The method places and plans for one person at a time. For a team, run it per person and compare the ranked lists: tasks that score high for several people are the shared opportunities, and a shared Project or skill for one of them is usually the first team-level win.

As an advisory engagement it works as a diagnostic: an analyst runs the Advanced or Expert pipeline with a client, delivers the package, and the top-scoring opportunity becomes the subject of a build or a pilot. Keep client work in the `engagements/` folder, which git ignores.

## Changing the rules

A weight, band, gate or level changes by editing `data/canon.json`, bumping the version, rebuilding, and recording the reason. Design decisions are written up in the ADRs. If a result looks wrong to you, open a rubric challenge issue with the inputs and the arithmetic line.
