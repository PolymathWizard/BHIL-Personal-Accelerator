# P08 Tool Gap Analysis: the smallest tool that works

This is the only file in the skill that names product features. Features, plan limits and names change often. Before you recommend anything here, check it against the product's current documentation, and tag what you could not check as UNCORROBORATED. Last reviewed for canon v0.1.0.

## Contents

- The ladder of tools
- Choosing the smallest tool
- Level by level
- Guardrails that come with each tool
- When the person does not use Claude
- Scheduling the re-audit
- What this step produces

## The ladder of tools

Each rung does everything the one below it does, at a higher setup and upkeep cost. Climb only when the rung below has stopped being enough.

| Rung | Tool | What it adds | Setup | Level |
| --- | --- | --- | --- | --- |
| 1 | A good prompt in a chat | A better first answer | Minutes | Beginner |
| 2 | A saved prompt | No retyping | Minutes | Beginner |
| 3 | Custom instructions | Your preferences apply everywhere | 15 minutes | Intermediate |
| 4 | A Project with knowledge files | The AI already knows this workstream | 30 to 60 minutes | Intermediate |
| 5 | Memory | The AI carries facts between chats | Settings | Intermediate |
| 6 | A connector | The AI reads the live source: files, mail, calendar | 15 minutes plus permission | Advanced |
| 7 | A skill | A repeatable procedure with its own instructions and scripts | 1 to 3 hours | Advanced |
| 8 | A scheduled task | The work starts without you | 30 minutes | Advanced |
| 9 | Subagents | Separate workers with their own context and tools | Half a day | Expert |
| 10 | Hooks | Rules enforced by the system instead of requested in a prompt | Half a day | Expert |
| 11 | Plugins and MCP servers | Packaged, shareable capabilities and new integrations | Days | Expert |
| 12 | Evals | Repeatable tests that tell you when a change made things worse | Days | Expert |

## Choosing the smallest tool

For each top opportunity ask, in order, and stop at the first yes:

1. Would a better-written request fix it? Then rung 1.
2. Is the same request typed repeatedly? Rung 2.
3. Is the same background re-explained? Rungs 3 to 5.
4. Is the input copied by hand from another app? Rung 6.
5. Does the task have several steps that must happen the same way each time? Rung 7.
6. Should it happen on a schedule, or before the person sits down? Rung 8.
7. Is one conversation too small to hold it, or does a check need to be independent of the work? Rung 9.
8. Must a rule hold even when the model is asked to break it? Rung 10.

If the answer points above the person's level, recommend the highest rung inside their level, and record the higher rung as the reason to level up.

## Level by level

### Beginner: chat only

Rungs 1 and 2. Any assistant. Teach the four-part request: who the AI should be for this task, the situation and audience, an example of good, and the format wanted back. Save the ones that work in a note. No connectors, no automation.

### Intermediate: Projects and instructions

Rungs 3 to 5. One Project per top workflow, holding the About note, two or three strong past examples, and a short instruction. Custom instructions carry tone and standing rules. Memory, where available, is reviewed once a month so it does not keep stale facts. Private or incognito chats are the place for anything that should not be remembered.

### Advanced: skills, connectors, schedules

Rungs 6 to 8. Connect files, mail and calendar with the narrowest permission offered. Turn the top Build opportunity into a skill: a folder with a `SKILL.md` that states when to use it and what to do, plus any reference files and small scripts. Schedule one recurring task that produces a draft for review, never a sent message.

Skill facts to rely on (VERIFIED against the vendor's authoring guidance at the time of the canon, re-check before use): a skill needs a name and a description; the description must say what the skill does and when to use it and is what triggers it; keep the main file short and put detail in reference files that load only when needed; write three test cases before writing long instructions.

### Expert: agents, hooks, plugins, evals

Rungs 9 to 12. Use subagents when work can be split and when a reviewer must not share context with the author. Use hooks to block actions that send, publish or delete until a person approves, because instructions in a context file are guidance and a hook is enforcement. Package what works as a plugin so it can be versioned and shared. Keep an eval set for every skill that matters, and run it before and after each change.

A multi-agent setup has to beat a measured single-agent baseline to earn its cost. If it does not, remove it.

## Guardrails that come with each tool

| Tool | The rule that travels with it |
| --- | --- |
| Saved prompts | No client names or secrets inside the saved text |
| Projects | Remove files when the project ends |
| Memory | Review monthly. Delete what is stale or sensitive. |
| Connectors | Narrowest permission. Read-only where offered. Disconnect what you do not use. |
| Skills | Read every script before installing someone else's skill. No network calls you did not expect. |
| Scheduled tasks | Output is a draft. A person sends. Check weekly that it still runs. |
| Subagents | Agents that read untrusted material get no tools that act |
| Hooks | Block send, publish and delete by default |
| Plugins | Pin the version. Review updates. |

In regulated organisations some of these features are switched off by default. Ask what is approved before recommending anything above rung 2. If the answer is "nothing", gate G1 applies to the affected tasks and the package says so.

## When the person does not use Claude

Rungs 1 to 5 exist in every major assistant under different names: saved prompts, custom instructions, projects or workspaces with files, memory. Recommend by function and let the person map it to their tool. The prompts in the repository's `prompts` folder run in any chat assistant. Skills follow an open format that several tools read, and `AGENTS.md` is the cross-tool name for a context file. Above rung 8, say plainly that the instructions assume Claude Code and the person will need to translate.

## Scheduling the re-audit

P11 runs every 30 days. At Beginner and Intermediate it is a calendar reminder and a prompt. At Advanced and Expert, offer to set it up as a scheduled task that:

1. Reads the last package and the metrics sheet.
2. Asks for, or reads, this month's numbers.
3. Reports what changed, what was not used, and what to retire.
4. Proposes one lesson to turn into a prompt, a rule or a check.
5. Produces a draft delta report. It changes nothing by itself.

## What this step produces

For each top opportunity: the rung chosen, why not the rung below, why not the rung above, setup time, and any blocker (plan, policy, missing permission). This fills sections 5 and 7 of the package.
