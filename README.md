# BHIL Personal Accelerator

**REF ACCEL-001 · version 0.1.0 · DRAFT**

Find where AI pays in your own work, and build what compounds. A Claude skill, an eleven-prompt set and a handful of small analysis tools that look at what you actually do, score every recurring task from 1 to 100, and hand you a plan sized to your level: beginner, intermediate, advanced or expert.

![Animated overview: a week of work becomes a list, the rules are locked, ten tasks are scored, gates hold two back, a level is placed, and the package and the 30-day loop are laid out](docs/assets/promo/personal-accelerator-promo.gif)

*A 35-second cut of the promo film. Every task and score on screen belongs to an invented example person. [Watch the full film (2:15, with sound)](docs/assets/promo/BHIL_Personal_Accelerator_Promo.mp4).*

Barry Hurd Intelligence Lab · *Human-Directed. AI-Enabled. Commercially Tested.*

**Jump to:** [Start here](#start-here) · [What you get](#what-you-get) · [The four levels](#the-four-levels) · [How a task is scored](#how-a-task-is-scored) · [A worked example](#a-worked-example) · [Learning resources](#learning-resources) · [Tools](#quick-start-with-the-tools) · [Install the skill](#install-the-skill) · [Privacy](#what-it-reads-and-what-it-never-does) · [Getting help](#getting-help)

## Why this exists

Most advice on using AI starts with the tool. This starts with your week. It builds a list of the things you do again and again, scores each one on rules that are fixed before any data comes in, and tells you three things: where to start, what to leave alone, and what to do tomorrow morning.

**About "10X".** A 10X candidate is a single task that scores high enough to hand over with a review step: frequent, templated, easy to check, low risk. Most people have one to three. Nobody's whole job is one. Every time estimate in a package is labelled as an estimate until you have measured it.

## Start here

![Four ways in, from one prompt to the full skill](docs/assets/figures/png/SG11_ways-in.png)

| You are | Do this first | Time |
| --- | --- | --- |
| New to AI, nothing installed | Paste [the fifteen-minute prompt](prompts/quick-start.md) into any chat assistant | 15 min |
| Curious, want to see your own numbers | Open [the Leverage Finder](docs/tools/leverage-finder.html) in a browser. It works offline. | 10 min |
| Using Claude and want the full run | [Install the skill](#install-the-skill) and say "run the Personal Accelerator" | 60 to 90 min |
| Comfortable in a terminal | `python3 accelerate.py place --interview`, then [the analysis tools](docs/analysis-tools.md) | 20 min |
| Building for a team or clients | Read [the method](docs/method.md) and [status and evidence](docs/status-and-evidence.md) | 20 min |

## What you get

One document, ten sections. Every section appears at every level, shorter at lower levels, so the package grows with you. See [a complete worked example](examples/maya-package.md).

![One package, ten sections, sized to the level](docs/assets/figures/png/SG10_package.png)

## The four levels

Your level is worked out from samples of your work, not from how confident you feel. Each level gets different tools and a different amount of plan.

![Four levels, each with its own tools and its own package](docs/assets/figures/png/SG04_four-levels.png)

Your own rating is recorded and shown beside what the samples showed. It is never added in. When fewer than four of the six areas rest on something that was actually seen, the package is built one level lower.

![The level comes from the work. Self-rating never counts.](docs/assets/figures/png/SG05_placement.png)

Full detail: [the four levels](docs/reference/levels.md).

## How a task is scored

Seven questions, 1 to 5 points each, weighted to a score out of 100. Two are worked out from numbers you can log.

![Seven questions score a task, and two of them are measured](docs/assets/figures/png/SG02_scoring-rubric.png)

The score picks a band. Then five gates can lower the result. None can raise it.

![Four bands, and five gates that can only lower a result](docs/assets/figures/png/SG03_bands-and-gates.png)

Full rules, with every anchor: [scoring rubric](docs/reference/rubric.md).

## A worked example

An invented operations manager, four weeks of time log, ten tasks. The tools in this repository produced every number.

![Ten tasks in, one 10X candidate out, two held back by gates](docs/assets/figures/png/SG06_worked-example.png)

Three things to notice. The biggest block of time (client email, 165 hours a year) is not the best opportunity, because replies vary and go straight to clients. A task that scores 68 is kept human because it uses client billing data. And only one task in ten is a 10X candidate. Files: [`examples/`](examples/README.md).

## The method: COMPASS

Seven phases, eleven prompts. Rules are locked first. People approve at four points.

![Seven phases, eleven prompts, and four stops for a person](docs/assets/figures/png/SG01_method.png)

| Phase | Prompts | Answers |
| --- | --- | --- |
| Calibrate | P01 Canon Lock, P02 Intake and Consent, P03 Level Placement | What are the rules, what may be looked at, where are you starting? |
| Observe | P04 Work Inventory | What do you actually do? |
| Map | P05 Task Decomposition | Where does your judgment sit? |
| Prioritize | P06 Suitability Scoring | What pays back, and what stays human? |
| Architect | P07 Knowledge Architecture, P08 Tool Gap Analysis | What is the smallest setup that works? |
| Ship | P09 Package Generation, P10 Roadmap and Metrics | What do you do in the next 30, 60 and 90 days? |
| Sustain | P11 Re-Audit and Compound | What changed, what gets retired, what did we learn? |

Every recommendation names the smallest tool that does the job.

![Twelve rungs of tooling. Stop at the first one that works.](docs/assets/figures/png/SG09_tool-ladder.png)

And every month the plan is checked against what actually happened.

![Every thirty days: compare, retire, and compound one lesson](docs/assets/figures/png/SG12_re-audit-loop.png)

More: [the method](docs/method.md), [quick wins](docs/quick-wins.md), [second brain](docs/second-brain.md), [the prompts](prompts/README.md).

## Learning resources

The Accelerator tells you where AI pays in your work. It does not teach you the tools. The [learning resources](docs/resources/index.md) section points to courses, guides and frameworks that do: 17 scored in a BHIL QUADRA market report, 37 verified afterwards, and a longer directory, each with its address, price, level and one honest caution.

![Three free vendor academies lead, and none of them is neutral](docs/assets/figures/png/SG14_quadra-quadrant.png)

| Page | Use it for |
| --- | --- |
| [Where to go next](docs/resources/index.md) | Start-here paths and five checks before you spend time or money |
| [Resource library](docs/resources/library.md) | Every entry in one place |
| [By level and by gap](docs/resources/by-level.md) | One thing to study for your level and your biggest gap |
| [QUADRA report](docs/resources/quadra-report.md) | The method, weights and every metric score |
| [Verification supplement](docs/resources/supplement.md) | What changed, and what could not be confirmed |

```bash
python3 accelerate.py resources --level beginner --dimension discernment --free
```

Courses are retired and repriced every month. Each entry carries the date it was observed. Check the page before you commit.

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

Each command is described in [analysis tools](docs/analysis-tools.md).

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

![It reads what you approve, and five things never happen](docs/assets/figures/png/SG08_privacy.png)

Every claim the Accelerator makes about your work carries a tag that says what it rests on.

![Five tags say how much weight a claim can bear](docs/assets/figures/png/SG07_evidence-tags.png)

More: [privacy and guardrails](docs/privacy.md), [evidence tiers](docs/evidence-tiers.md), [SECURITY.md](SECURITY.md).

## Getting help

![Five kinds of problem, and where each one goes](docs/assets/figures/png/SG13_support-routing.png)

Start with the [troubleshooting table](docs/getting-started.md#if-something-does-not-work) and the [FAQ](docs/faq.md). Then see [SUPPORT.md](SUPPORT.md) for which issue form to use and what to bring.

## Repository map

```text
data/canon.json                    the rules: weights, bands, gates, levels (edit this)
data/resources-supplement.json     verified learning resources (edit this), with resources-map.json and quadra-scores.csv
skills/personal-accelerator/       the Claude skill
  SKILL.md                         pipeline and non-negotiables
  references/                      one page per step, one playbook per level
  assets/                          package template, opportunity card, context file template
  scripts/                         score, placement, timelog, folders, chats, check_package
prompts/                           P01 to P11 for any chat assistant, plus four prompt libraries
docs/                              guide pages, reference pages, ADRs, the Leverage Finder
docs/resources/                    learning-resource library, the QUADRA report and its verification supplement
docs/assets/figures/               fourteen support graphics as PNG and SVG, and their generator
docs/assets/promo/                 the promo film: full cut, short cut and the README GIF
examples/                          a complete synthetic worked example
evals/                             test scenarios for the skill
tools/build.py                     generate derived files; --check is the drift gate
tools/validate.py                  design invariants for canon, skill, prompts, links and figures
tools/selftest.py                  regression tests that name their bugs
tools/dash_gate.py                 no em or en dashes, checked on raw bytes
tools/package_skill.py             deterministic skill archive in dist/
accelerate.py                      one front door for the analysis tools
```

## One source of truth

`data/canon.json` holds every weight, band, gate and level. `tools/build.py` generates the skill's copy of the canon, the reference pages, the browser tool's rules and the worked example outputs from it. The drift gate fails CI if a generated file is edited by hand, and a test runs the browser tool's scoring against the Python scoring so the two cannot disagree. Ten of the fourteen figures read the same file. See [figures](docs/figures.md).

```bash
python3 tools/validate.py && python3 tools/selftest.py && python3 tools/build.py --check
```

## Status

Version 0.1.0 is a draft. The tools are tested. The rubric weights are reasoned defaults that have not yet been tuned on real engagements, and the skill has not yet been run through its eval scenarios with users. What is checked and what is not: [status and evidence](docs/status-and-evidence.md).

## Contributing and licensing

Corrections and rubric challenges are welcome through the issue forms. See [CONTRIBUTING.md](CONTRIBUTING.md). Code is MIT ([LICENSE](LICENSE)). Written content, prompts, figures and the skill text are CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)). Sources and third-party names are credited in [NOTICE.md](NOTICE.md).

---

Part of the Barry Hurd Intelligence Lab family of evidence-tagged frameworks. Workshops and advisory inquiries: [barryhurd.com](https://barryhurd.com).
