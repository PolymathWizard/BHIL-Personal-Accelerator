# BHIL Personal Accelerator

**REF ACCEL-001 · version 0.1.0 · DRAFT**

Find where AI pays in your own work, and build what compounds. A Claude skill, an eleven-prompt set and a handful of small analysis tools that look at what you actually do, score every recurring task from 1 to 100, and hand you a plan sized to your level: beginner, intermediate, advanced or expert.

![Seven phases from Calibrate to Sustain, and four levels from Beginner to Expert](docs/assets/compass-overview.svg)

Barry Hurd Intelligence Lab · *Human-Directed. AI-Enabled. Commercially Tested.*

## What it does

Most advice on using AI starts with the tool. This starts with your week. It builds a list of the things you do again and again, scores each one on rules that are fixed before any data comes in, and tells you three things: where to start, what to leave alone, and what to do tomorrow morning.

You get an implementation package with ten sections: your level, a map of your workflows, a ranked opportunity list with the arithmetic shown, starter prompts written from your own examples, Project and instruction templates, a second-brain setup, an automation backlog, a privacy checklist, metrics, and a 30, 60 and 90-day plan. See [a complete worked example](examples/maya-package.md).

**About "10X".** A 10X candidate is a single task that scores high enough to hand over with a review step: frequent, templated, easy to check, low risk. Most people have one to three. Nobody's whole job is one. Every time estimate in a package is labelled as an estimate until you have measured it.

## Start here

| You are | Do this first | Time |
| --- | --- | --- |
| New to AI, nothing installed | Paste [the fifteen-minute prompt](prompts/quick-start.md) into any chat assistant | 15 min |
| Curious, want to see your own numbers | Open [the Leverage Finder](docs/tools/leverage-finder.html) in a browser. It works offline. | 10 min |
| Using Claude and want the full run | [Install the skill](#install-the-skill) and say "run the Personal Accelerator" | 60 to 90 min |
| Comfortable in a terminal | `python3 accelerate.py place --interview`, then [the analysis tools](docs/analysis-tools.md) | 20 min |
| Building for a team or clients | Read [the method](docs/method.md) and [status and evidence](docs/status-and-evidence.md) | 20 min |

## The four levels

Your level is worked out from samples of your work, not from how confident you feel. Each level gets a different package and a different set of tools.

| Level | You are here if | Tools assumed | Your package centres on |
| --- | --- | --- | --- |
| Beginner | You use chat now and then. Nothing reusable yet. | Any chat assistant | Three opportunities, ten prompts from your own tasks, a checking habit |
| Intermediate | You use AI weekly and re-explain your work often | Projects, custom instructions, memory | Ten opportunities, two or three Projects, a simple knowledge structure |
| Advanced | Projects in active use, an app or two connected | Skills, connectors, scheduled tasks | Drafted skills, one scheduled draft, a context file |
| Expert | You build skills, agents or automations | Claude Code, subagents, hooks, plugins, evals | Portfolio cleanup, independent review, enforced guardrails, a compounding loop |

Full detail: [the four levels](docs/reference/levels.md).

## The method: COMPASS

Seven phases, eleven prompts. Rules are locked first. People approve at four points.

`CALIBRATE → OBSERVE → MAP → PRIORITIZE → ARCHITECT → SHIP → SUSTAIN`

| Phase | Prompts | Answers |
| --- | --- | --- |
| Calibrate | P01 Canon Lock, P02 Intake and Consent, P03 Level Placement | What are the rules, what may be looked at, where are you starting? |
| Observe | P04 Work Inventory | What do you actually do? |
| Map | P05 Task Decomposition | Where does your judgment sit? |
| Prioritize | P06 Suitability Scoring | What pays back, and what stays human? |
| Architect | P07 Knowledge Architecture, P08 Tool Gap Analysis | What is the smallest setup that works? |
| Ship | P09 Package Generation, P10 Roadmap and Metrics | What do you do in the next 30, 60 and 90 days? |
| Sustain | P11 Re-Audit and Compound | What changed, what gets retired, what did we learn? |

## How a task is scored

Seven things, 1 to 5 points each, weighted to a score out of 100. Two of them are worked out from numbers you can measure.

| Dimension | Weight | The question |
| --- | --- | --- |
| Frequency | 15 | How many times a month? |
| Time per occurrence | 15 | How many minutes each time? |
| Structure | 15 | How alike is it each time? |
| Context available | 10 | Could an AI read what it needs? |
| Checkability | 15 | Would you spot a mistake cheaply? |
| Safety and reversibility | 15 | What happens if a wrong one goes out? |
| Value | 15 | Who would notice if it were twice as good? |

80 to 100 means Automate. 60 to 79 means Build a reusable tool. 40 to 59 means Assist. Below 40 means Keep human. Five gates can lower a result and never raise one: regulated data, frontier risk, core skill, unverifiable output, irreversible action. Full rules: [scoring rubric](docs/reference/rubric.md).

## Quick start with the tools

Python 3.9 or later, standard library only. No install step, no network calls.

```bash
git clone https://github.com/PolymathWizard/BHIL-Personal-Accelerator.git
cd BHIL-Personal-Accelerator

python3 accelerate.py place --interview              # where am I starting from?
python3 accelerate.py folders ~/Documents/Work       # what do I keep remaking? (names and dates only)
python3 accelerate.py timelog examples/maya-week-log.csv --out my-tasks.csv
python3 accelerate.py score examples/maya-tasks.csv  # ranked opportunities with the arithmetic
python3 accelerate.py check examples/maya-package.md --level intermediate
```

## Install the skill

**Claude app.** Download [`dist/personal-accelerator.zip`](dist/personal-accelerator.zip) and upload it in the skills area of your settings. Skills need code execution switched on. Then say: "Run the Personal Accelerator on my work."

**Claude Code.**

```bash
/plugin marketplace add PolymathWizard/BHIL-Personal-Accelerator
/plugin install personal-accelerator@bhil-personal-accelerator
```

Or copy `skills/personal-accelerator/` into `~/.claude/skills/`.

**Other tools.** The skill follows the open Agent Skills format. Copy the folder to wherever your tool reads skills. [`AGENTS.md`](AGENTS.md) carries the working rules for any coding agent. The [prompts](prompts/README.md) run in any chat assistant with nothing installed.

Menu names and plan limits change. If a step does not match what you see, check your tool's current help pages. Details: [getting started](docs/getting-started.md).

## What it reads, and what it never does

| With your yes | Never |
| --- | --- |
| What you type and paste | Reads a source you did not approve |
| A time log you kept | Opens file contents when names and dates answer the question |
| File names and dates in a folder you name | Prints more than seven words of anything from a chat export |
| Chat export titles | Sends, publishes, schedules or deletes without your approval |
| Connected apps, at Advanced and above, metadata first | Copies passwords, keys or regulated data into any output |

The analysis scripts are short and readable. Read them before you run them. More: [privacy and guardrails](docs/privacy.md).

## Repository map

```text
data/canon.json                    the rules: weights, bands, gates, levels (edit this)
skills/personal-accelerator/       the Claude skill
  SKILL.md                         pipeline and non-negotiables
  references/                      one page per step, one playbook per level
  assets/                          package template, opportunity card, context file template
  scripts/                         score, placement, timelog, folders, chats, check_package
prompts/                           P01 to P11 for any chat assistant, plus four prompt libraries
docs/                              guide pages, reference pages, ADRs, the Leverage Finder
examples/                          a complete synthetic worked example
evals/                             test scenarios for the skill
tools/build.py                     generate derived files; --check is the drift gate
tools/validate.py                  design invariants for canon, skill, prompts and links
tools/selftest.py                  regression tests that name their bugs
tools/dash_gate.py                 no em or en dashes, checked on raw bytes
tools/package_skill.py             deterministic skill archive in dist/
accelerate.py                      one front door for the analysis tools
```

## One source of truth

`data/canon.json` holds every weight, band, gate and level. `tools/build.py` generates the skill's copy of the canon, the reference pages, the browser tool's rules and the worked example outputs from it. The drift gate fails CI if a generated file is edited by hand, and a test runs the browser tool's scoring against the Python scoring so the two cannot disagree.

```bash
python3 tools/validate.py && python3 tools/selftest.py && python3 tools/build.py --check
```

## Status

Version 0.1.0 is a draft. The tools are tested. The rubric weights are reasoned defaults that have not yet been tuned on real engagements, and the skill has not yet been run through its eval scenarios with users. What is checked and what is not: [status and evidence](docs/status-and-evidence.md).

## Contributing and licensing

Corrections and rubric challenges are welcome through the issue forms. See [CONTRIBUTING.md](CONTRIBUTING.md). Code is MIT ([LICENSE](LICENSE)). Written content, prompts and the skill text are CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)). Sources and third-party names are credited in [NOTICE.md](NOTICE.md).

---

Part of the Barry Hurd Intelligence Lab family of evidence-tagged frameworks. Workshops and advisory inquiries: [barryhurd.com](https://barryhurd.com).
