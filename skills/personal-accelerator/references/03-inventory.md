# P04 Work Inventory

The inventory is the list of things the person does repeatedly, with how often and how long. Everything downstream depends on it. Build it from evidence where you can and from memory where you must, and tag each row so the difference stays visible.

## Contents

- What counts as a task
- Sources, best first
- Running the three analysis scripts
- Turning findings into inventory rows
- Finding the tasks people forget
- When the evidence is thin
- Output of this step

## What counts as a task

A task belongs in the inventory when it has an output someone could look at, and it happens more than twice a year. "Weekly client status report" is a task. "Communication" is not. If a row cannot be finished in one sitting, split it.

Aim for 8 to 25 rows. Fewer than 8 usually means tasks are too broad. More than 25 means it is time to merge the small ones.

## Sources, best first

| Source | Gives you | Evidence tag | Level |
| --- | --- | --- | --- |
| A time log kept for one to four weeks | Frequency and duration, measured | VERIFIED at three or more entries | all |
| File names and dates in a work folder | Recurring documents and their cadence | VERIFIED for counts | Intermediate and up |
| Calendar recurring events | Standing meetings and their prep | VERIFIED | Advanced and up |
| Chat history titles | What they already ask AI for, repeatedly | VERIFIED for counts | Intermediate and up |
| Project and thread titles | Workstreams | VERIFIED | Intermediate and up |
| Sent mail subjects and counts | Repeated correspondence types | VERIFIED for counts | Advanced and up |
| Repository and vault structure | Build and writing routines | VERIFIED | Expert |
| The person's description of a typical week | Everything else | STATED | all |

Two sources that agree make a row CORROBORATED. Use only sources marked "yes" in the consent table.

## Running the three analysis scripts

Each script reads one thing and prints markdown. None of them sends data anywhere.

```bash
python3 scripts/timelog.py log.csv --out tasks.csv
```

Input is a CSV with `date,task,minutes`. Similar names are grouped after dates and numbers are removed. Output is a draft inventory with `per_month` and `minutes` filled in. A task seen three or more times is VERIFIED. One seen once or twice is UNCORROBORATED: it may be monthly work, or it may be a one-off.

```bash
python3 scripts/folders.py /path/to/work/folder
```

Reads file names and modified dates. Never opens a file. Groups names that differ only by date, number or version word, and reports each family of three or more with an estimated cadence. A family is a recurring output. It does not tell you how long the work takes, so ask.

```bash
python3 scripts/chats.py conversations.json
python3 scripts/chats.py conversations.json --openers
```

Reads conversation titles and dates from a chat export. With `--openers` it also reads the first seven words the person typed in each conversation, to find requests they retype. It never prints more than those seven words and never reads replies. A topic with many conversations is a Project candidate. A repeated opener is a saved-prompt candidate. If the file layout is not recognised the script says INCONCLUSIVE.

If the person prefers, they run these themselves and paste the output. That keeps their files out of the session entirely.

## Turning findings into inventory rows

For each candidate, fill the first three columns from evidence, then judge five columns together with the person in P06.

| Column | Meaning | Source |
| --- | --- | --- |
| task | Short name of the output | evidence or the person |
| per_month | Times a month. Weekly is 4.3, daily is 22, quarterly is 0.33. | log, file dates, calendar |
| minutes | Minutes each time, including the fiddly parts | log, or ask |
| structure, context, checkability, safety, value | 1 to 5, judged in P06 | anchors in `references/00-canon.md` |
| regulated, frontier, core_skill | yes or no, trip gates | the person |
| evidence | Weakest tag among frequency and duration | you |
| notes | What the row rests on | you |

Tag the row by its weakest number. A VERIFIED file count with a guessed duration is STATED.

## Finding the tasks people forget

People list the big visible work and forget the glue. Ask:

- "What do you do every Monday morning? Every Friday afternoon? At month end?"
- "What do you copy from one place and paste into another?"
- "What do you write the same email about, again and again?"
- "What do you prepare before each recurring meeting, and what do you send after it?"
- "What do you look up repeatedly because you cannot remember where it is?"
- "What do you do for other people that is not in your job description?"

Glue tasks are often the best early wins: frequent, structured and easy to check.

## When the evidence is thin

- No log and no files: build the inventory from a described week, tag every row STATED, and make "keep a time log for two weeks" the first item in the 30-day plan. Give them the three-column format.
- The person estimates durations: people tend to underestimate short frequent tasks. Record the estimate as STATED and say it should be measured.
- A scan finds nothing: report what was scanned and call the result INCONCLUSIVE. An empty scan does not mean there is no recurring work.

## Output of this step

A task inventory in the `assets/task-inventory-template.csv` format with the first three columns filled, every row tagged, and a count of rows by evidence tag. No approval stop here. Continue to P05.
