# Getting started

Four ways to run the Personal Accelerator. They use the same rules and give comparable results. Pick the one that matches the tools you already have.

![Four ways in, from one prompt to the full skill](assets/figures/png/SG11_ways-in.png)

| Path | You need | You get | Time |
| --- | --- | --- | --- |
| 1. One prompt | Any chat assistant | Top three opportunities | 15 min |
| 2. The Leverage Finder | A web browser | Your ranked list, computed exactly | 10 min |
| 3. The Claude skill | Claude with skills available | The full package | 60 to 90 min |
| 4. The command line tools | Python 3.9 or later | Reports from your own log, folders and chat export | 20 min |

Many people do path 2 first, then path 3.

## Before you begin

Two things make every path work better.

**Keep a simple log for a week or two.** Three columns: date, task, minutes. A spreadsheet or a note is fine. Measured numbers beat remembered ones, and the tools mark the difference.

```text
date,task,minutes
2026-11-02,Weekly client status report,55
2026-11-02,Client email replies,40
```

**Know what is off limits.** If your employer or clients have rules about AI tools, find them. If a task involves health, personal, financial or client-confidential data, you will describe that task instead of pasting it.

## Path 1: one prompt

1. Open [the fifteen-minute prompt](prompts/quick-start.md).
2. Copy the text in the grey box into a new chat with any assistant.
3. Answer the five questions.

You get a ranked table and three opportunity cards with a starter prompt each. The assistant does the arithmetic and shows its working. Add up one row yourself to check it.

For the full run without installing anything, use [the eleven prompts](prompts/index.md) in order in a single chat.

## Path 2: the Leverage Finder

1. Open [the Leverage Finder](tools/leverage-finder.html). In a downloaded copy of the repository it is the file `docs/tools/leverage-finder.html`. Double-click it.
2. Add each recurring task: what it is, times a month, minutes each, and five short questions.
3. Read the ranked list. Download it as a CSV if you want to keep it.

The page does the scoring in your browser with the same rules as everything else here. Nothing you type is sent anywhere. Your list is saved in that browser only, if the browser allows it.

## Path 3: the Claude skill

**In the Claude app**

1. Download `dist/personal-accelerator.zip` from the repository.
2. In your settings, find the skills area and upload the zip. Skills need code execution switched on.
3. Start a chat and say: "Run the Personal Accelerator on my work." For a short version say: "Run the Personal Accelerator fast path."

**In Claude Code**

```bash
/plugin marketplace add PolymathWizard/BHIL-Personal-Accelerator
/plugin install personal-accelerator@bhil-personal-accelerator
```

Or copy the folder `skills/personal-accelerator/` into `~/.claude/skills/` for all projects, or into `.claude/skills/` inside one project.

**In other tools that read Agent Skills**

Copy `skills/personal-accelerator/` to the folder your tool reads skills from. The skill's main file avoids product-specific syntax. Steps that need connectors, scheduling or subagents are confined to one reference file, and you will need to map those to your tool.

!!! note "Menus and plans change"
    Where skills are uploaded, which plans include them, and what the plugin commands are called all change over time. In some regulated organisations skills are switched off by default. If a step here does not match what you see, check your tool's current help pages. This page was written for canon v0.1.0.

**What to expect in a run**

The skill restates the scoring rules, asks about your work, and shows you a consent table before it looks at anything. It stops for your approval four times: after consent, after it places your level, after it ranks your tasks, and when the package is drafted. You can stop after any of those and still have something useful.

## Path 4: the command line tools

```bash
git clone https://github.com/PolymathWizard/BHIL-Personal-Accelerator.git
cd BHIL-Personal-Accelerator
python3 accelerate.py
```

No install step. The tools use only the Python standard library and make no network calls.

A typical first session:

```bash
python3 accelerate.py place --interview                    # your level, from six questions
python3 accelerate.py timelog my-log.csv --out my-tasks.csv # log to draft inventory
# open my-tasks.csv and fill the five 1 to 5 columns
python3 accelerate.py score my-tasks.csv --out opportunities.md
```

Each command is described in [analysis tools](analysis-tools.md). To try them on sample data first, use the files in `examples/`.

## What to do with the result

1. Do the "tomorrow" action. It is designed to take under 30 minutes.
2. Try the top opportunity on its next real instance.
3. Keep the time log going.
4. Put the re-audit date in your calendar and run [P11](prompts/P11-re-audit-and-compound.md) in 30 days.

One new thing at a time. Add a second only after the first has been used five times.

## If something does not work

| Problem | Try |
| --- | --- |
| The skill does not start | Say "run the Personal Accelerator" exactly, or name the skill. Check that it is enabled. |
| The zip is rejected | The archive must contain the folder `personal-accelerator` with `SKILL.md` inside it. Use the one in `dist/`, or rebuild with `python3 tools/package_skill.py`. |
| Scripts cannot run in your environment | The skill falls back to showing the arithmetic by hand. You can also run path 2 or path 4 yourself and paste the output. |
| `python3` is not found | Install Python from python.org, or use path 1 or 2. |
| The chat tool reports nothing found | Export formats change. The tool says INCONCLUSIVE instead of guessing. Use a time log. |
| The ranking looks wrong | Check the inputs for that row first. If the inputs are right and the result still looks wrong, open a rubric challenge issue. |

Still stuck? The [support](support.md) page says where each kind of problem goes and what to bring.
