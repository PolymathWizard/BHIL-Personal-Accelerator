# Analysis tools

Seven small commands. Six look at your own material and print a report. One looks up what to study next. They share three properties:

- **Standard library Python only.** Nothing to install beyond Python 3.9 or later.
- **No network.** Nothing you run here sends data anywhere.
- **No surprise writes.** A command writes a file only when you give it `--out`.

Run them through one front door from the repository folder:

```bash
python3 accelerate.py            # lists the commands
python3 accelerate.py score --help
```

The scripts themselves live in `skills/personal-accelerator/scripts/`, so the skill uses exactly the same code. They are short. Read them before you run them on your own files.

| Command | Question it answers | Reads | Evidence it produces |
| --- | --- | --- | --- |
| `place` | Where am I starting from? | Your answers | Level and confidence |
| `timelog` | How often and how long, really? | A three-column log | VERIFIED frequency and duration |
| `folders` | What do I keep remaking? | File names and dates | VERIFIED counts and cadence |
| `chats` | What do I keep asking AI for? | Chat export titles | VERIFIED counts |
| `score` | Where does AI pay off? | Your task inventory | Ranked list with arithmetic |
| `check` | Is this package complete? | A package file | Findings |
| `resources` | What should I study next? | The resource library that ships with the skill | A filtered list with cautions |

There is also [the Leverage Finder](tools/leverage-finder.html), a single web page that does what `score` does, in a browser, offline.

## place

```bash
python3 accelerate.py place --interview
python3 accelerate.py place answers.json
```

Asks six questions, one per dimension, each with five described levels. Prints your maturity index, level, confidence and biggest gap.

In interview mode everything you say is recorded as STATED, so confidence will be Low and your working level is one below the computed one. That is deliberate. To get a High-confidence placement, fill in the answers file (template in the skill's `assets/placement-template.json`) with an `observed` score that someone has checked against an artifact, and an evidence tag for each.

## timelog

```bash
python3 accelerate.py timelog my-log.csv --out my-tasks.csv
```

Input is a CSV with `date,task,minutes`. Dates are `YYYY-MM-DD`. The tool groups entries with similar names (dates and numbers in a name are ignored), counts them, averages the minutes and estimates times a month from the length of the log rounded up to whole weeks.

Output is a draft task inventory with `per_month` and `minutes` filled in and the five judged columns blank. A task that appears three or more times is tagged VERIFIED. One or two appearances is UNCORROBORATED, because a single entry could be monthly work or a one-off.

One week of logging is enough to start. Four weeks catches the monthly tasks.

## folders

```bash
python3 accelerate.py folders ~/Documents/Work
python3 accelerate.py folders ~/Documents/Work --min 4 --out families.md
```

Walks a folder and reads file names, extensions and modified dates. It never opens a file. Names that differ only by a date, a number, a quarter or a word such as "final" or "v2" are grouped into a family. Each family of three or more is reported with its count, an estimated cadence and the latest date.

A family of similar files is a recurring output. The file system cannot tell you how long each one takes, so add that yourself or get it from a time log. If nothing is found the report says INCONCLUSIVE, which means only that this folder did not show a pattern.

## chats

```bash
python3 accelerate.py chats conversations.json
python3 accelerate.py chats conversations.json --openers
```

Reads the conversations file from a chat history export. By default it uses titles and dates only, and reports conversations by month and the topics that come up three or more times. A topic with many conversations is a candidate for a Project that holds the background once.

With `--openers` it also reads the first seven words of the first message you typed in each conversation, and reports openings you have typed three or more times. Those are candidates for a saved prompt or a skill. It never prints more than those seven words and never reads the assistant's replies.

Export layouts differ between tools and change over time. This reader handles the layouts it was tested on with synthetic fixtures. When it does not recognise a file it says INCONCLUSIVE instead of guessing.

## score

```bash
python3 accelerate.py score my-tasks.csv
python3 accelerate.py score my-tasks.csv --top 3
python3 accelerate.py score my-tasks.csv --out opportunities.md
python3 accelerate.py score my-tasks.csv --json
```

Scores each row of a task inventory and ranks the results. The inventory columns:

| Column | What to put |
| --- | --- |
| `task` | A short name for the output |
| `per_month` | Times a month. Weekly is 4.3, daily is 22, quarterly is 0.33 |
| `minutes` | Minutes each time |
| `structure` | 1 different every time, to 5 templated |
| `context` | 1 in someone's head, to 5 in files an AI can read |
| `checkability` | 1 cannot tell if it is wrong, to 5 objectively checkable |
| `safety` | 1 irreversible or regulated, to 5 draft only |
| `value` | 1 a chore, to 5 core to your work |
| `regulated`, `frontier`, `core_skill` | yes or no. These trip gates |
| `evidence` | VERIFIED, CORROBORATED, STATED, UNCORROBORATED or INFERENCE |
| `notes` | What the numbers rest on |

The report has a ranked table, a summary, one line of arithmetic per task and an explanation of every gate that changed a result. Rows with blanks are listed as not scored. They are never guessed.

"Hours back" multiplies today's hours by an assumed share of time saved for each disposition. It is always labelled INFERENCE. Measure before you rely on it.

## check

```bash
python3 accelerate.py check my-package.md --level beginner
```

Checks a finished package: all ten sections present and in order, evidence tags in the first three sections, the opportunity list within the cap for the level, a re-audit date, no promise wording, and no em or en dashes. A pass means these six checks found nothing. It does not mean the package is right.

## resources

```bash
python3 accelerate.py resources --level beginner --free
python3 accelerate.py resources --dimension discernment --confirmed
python3 accelerate.py resources --level intermediate --neutral --top 5
```

Filters the [learning-resource library](resources/index.md) by your level and the area you most want to build. `--free` keeps entries with a free route. `--confirmed` leaves out entries whose address nobody opened. `--neutral` keeps entries not tied to one vendor's tool, and works on the verified additions only. When nothing matches, it says INCONCLUSIVE, which means the library has a gap there.

The mapping of a resource to a level and an area is BHIL's judgment. Prices and addresses were read on the date shown in the output. Check the page.

## Try them on the example

```bash
python3 accelerate.py timelog examples/maya-week-log.csv
python3 accelerate.py score examples/maya-tasks.csv
python3 accelerate.py place examples/maya-placement.json
python3 accelerate.py check examples/maya-package.md --level intermediate
```

![Ten tasks in, one 10X candidate out, two held back by gates](assets/figures/png/SG06_worked-example.png)

The example is an invented person. Her finished package is on the [example package](example-package.md) page.

## How the tools are kept honest

- All weights and bands come from one file, so the commands, the skill and the browser page cannot disagree.
- A test runs the browser page's scoring against the Python scoring on the example tasks.
- Every regression test names the bug it prevents. Run them with `python3 tools/selftest.py`.
