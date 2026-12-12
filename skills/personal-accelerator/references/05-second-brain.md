# Second brain: the lightest setup that works

A second brain is a place outside your head where your working knowledge lives, arranged so it can be found and reused. With AI in the picture the useful question changes from "where do I file this?" to "what does my AI need to already know, so I never explain it twice?"

## Contents

- The one rule
- What the classic methods still give you
- What changed with AI
- The setup for each level
- The context file
- The compiled knowledge base
- Warning signs
- What this step produces

## The one rule

**Stop collecting. Start compiling.** Saving something is not the same as knowing it. This trap has a name, the collector's fallacy (CORROBORATED), and AI makes it worse because capture is now free. Judge a knowledge setup by what it helps you produce, not by how much it holds.

So the Accelerator never recommends capturing more. It recommends fewer, better, maintained pieces of context.

## What the classic methods still give you

| Method | The idea worth keeping | How it maps to AI work |
| --- | --- | --- |
| PARA (Projects, Areas, Resources, Archives) | Organise by what you are acting on, not by topic | One AI Project or folder per active project |
| CODE (Capture, Organize, Distill, Express) | Knowledge matters when it gets expressed | AI can do much of Organize and Distill. You keep the choice of what matters and the Express step. |
| Zettelkasten | Small notes, one idea each, linked | Small linked notes are easy for an AI to read and cite |
| Maps of Content | An index note that points to the notes on a theme | An index file an AI can navigate from |
| Evergreen notes | Notes written to be reused and improved | The kind of note worth putting in a Project |
| Getting Things Done | Get commitments out of your head into a trusted list | A task list an AI can read and help triage |

These descriptions are the authors' own framing of their methods (STATED). None has been tested as a whole in a controlled study that we found (UNCORROBORATED). Use them as vocabulary, not as doctrine.

## What changed with AI

Three things moved (INFERENCE from the sources credited in the repository):

1. **Organising got cheap.** An AI can sort, tag, summarise and link faster than you can. Elaborate filing schemes pay back less than they used to.
2. **Context became the scarce thing.** The limit on a good answer is usually what the AI knows about your situation at the moment you ask.
3. **Maintenance is still the failure point.** Any system decays when it grows faster than it is pruned. AI can now help with pruning, if you ask it to.

## The setup for each level

Recommend only the row for the person's working level. Mention the next row as where they are heading.

| Level | Setup | Time to set up | Upkeep |
| --- | --- | --- | --- |
| Beginner | One "About my work" note: role, audience, tone, five recurring outputs, things never to share. Paste it at the start of a chat. | 15 minutes | Update when your job changes |
| Intermediate | One Project per top workflow, each holding the About note, two or three good past examples and a short instruction. A four-folder PARA layout for files. | 1 to 2 hours | 10 minutes a month: remove stale files |
| Advanced | A context file the assistant reads automatically, plus Projects, plus connected apps so the AI reads the live source instead of a copy. | Half a day | Monthly review of the context file |
| Expert | A compiled knowledge base: raw sources, an AI-maintained set of linked notes, and a schema file that sets the rules. Scheduled lint. | 1 to 2 days | Weekly lint, quarterly restructure |

Do not move someone up a row to make the package look more impressive. A Beginner with a good About note gets more from AI than an Intermediate with six neglected Projects.

## The context file

A context file is a short plain-text file that tells an assistant how to work with you. In coding tools it is usually named `AGENTS.md` or `CLAUDE.md`. In chat tools the same content goes into custom instructions or a Project's instructions.

Draft it from `assets/context-file-template.md`. Keep it under 200 lines. It holds:

- Who you are and who your work is for.
- How you like answers (length, tone, format).
- Standing rules: what to always do, what never to do, what to ask before doing.
- Where things live: folders, tools, naming conventions.
- A short glossary: client names, project codenames, acronyms.
- Data rules: what must never be pasted, stored or sent.

Never put a password, an API key or regulated data in a context file. These files get synced, shared and backed up.

Treat it as living. When the AI gets something wrong twice for the same reason, add one line that prevents it. That habit, turning a lesson into a rule, is what makes the setup compound.

## The compiled knowledge base

For Experts. The pattern, described publicly by Andrej Karpathy in 2026 as an "LLM wiki" (VERIFIED that the description exists, STATED as to how well it works), has three layers:

1. **Raw sources.** Documents, transcripts, exports. Never edited.
2. **The wiki.** Linked markdown notes written and maintained by the AI: one per entity, concept or project, plus an index and a change log.
3. **The schema file.** A context file that sets conventions: note types, naming, linking rules, what to do on ingest.

And three operations:

| Operation | What happens | When |
| --- | --- | --- |
| Ingest | A new source is read and the relevant notes are created or updated. Index and log are updated. | When a source arrives |
| Query | Questions are answered from the wiki, with links to the notes used | Any time |
| Lint | A pass looks for contradictions, stale claims, orphan notes and missing links | Weekly, scheduled |

A notes app that stores plain markdown files works as the viewer. The point of the pattern is that knowledge is compiled once and kept current, instead of being re-derived from raw documents at every question.

Only recommend this to someone who already maintains context files and runs scheduled tasks. For anyone else it is a weekend project that becomes a neglected folder.

## Warning signs

Ask about these. Each one changes the recommendation.

| Sign | What it means | Recommendation |
| --- | --- | --- |
| Hundreds of saved links or notes never reopened | Collector's fallacy | Stop capturing for 30 days. Compile one note from what exists. |
| The same background pasted into many chats | No context file | Write the About note today |
| Several note apps, each partly used | Tool hopping | Pick one. Archive the rest. No new tools this quarter. |
| A folder tree four or more levels deep | Over-organisation | Flatten to PARA |
| Projects with out-of-date files | No pruning habit | Monthly ten-minute cleanup in the roadmap |
| "I cannot find it" more than weekly | Retrieval failing | Connect the source so the AI searches it, or compile an index note |

## What this step produces

Section 6 of the package: the recommended setup for the level, the specific first action, the upkeep habit, one explicit "stop doing" rule, and, from Intermediate up, a drafted context file.
