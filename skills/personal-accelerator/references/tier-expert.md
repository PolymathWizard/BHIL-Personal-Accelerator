# Level playbook: Expert

Index 76 to 100 with High confidence. The person builds skills, agents or automations and maintains context files. The aim of this package is a system that improves itself under supervision: independent review, enforced guardrails, tests on everything that matters, and a monthly loop that turns lessons into rules.

## Contents

- How to run the session
- The audit team
- What to build
- Portfolio questions
- The compounding loop
- The 90-day plan
- What this level deliberately leaves out
- Common problems at this level
- Staying sharp

## How to run the session

- Treat it as an engagement, not a chat: scoping, audit, review, package.
- Sources with consent: everything from Advanced, plus repositories, notes vaults, skill folders, agent definitions, hook and plugin configuration, automation logs.
- Read structure before contents: trees, file names, commit cadence, frontmatter.
- Score the whole inventory. Present up to twenty-five rows.
- The red-team pass is done by a separate agent that has not seen the scoring conversation.

## The audit team

Where subagents are available, split the work. Each worker gets the narrowest tools that do its job.

| Worker | Job | Tools | Hard limit |
| --- | --- | --- | --- |
| Orchestrator | Runs the pipeline, holds the canon, talks to the person | Delegation only | Does not read raw sources |
| Inventory scout | Builds the task inventory from approved sources | Read-only file and connector tools, the three scan scripts | No write tools. Returns a table, not file contents |
| Scorer | Fills and scores the inventory with the person's answers | `scripts/score.py` | Cannot change the canon |
| Red team | Tries to knock down the top five scores | Read-only | Has not seen the scoring conversation |
| Package writer | Fills the template | Write to the output folder only | Cannot send or publish |

Two rules carry over from BHIL's guardrail work: an agent that reads untrusted material holds no tools that act, and the reviewer shares no context with the author.

If subagents are not available, run the same roles in sequence and start a fresh conversation for the red-team pass.

## What to build

| Package section | Expert version |
| --- | --- |
| 1. Personal AI Profile | Full table, with a portfolio view: how many skills, agents, hooks, scheduled tasks exist and how many were used in the last 30 days |
| 2. Workflow Map | All major workflows, including the build and maintenance work on the AI setup itself |
| 3. Ranked Opportunity List | Up to twenty-five rows. Red-team findings shown beside the original scores |
| 4. Starter Prompt Library | Replaced by a prompt and skill registry: what exists, owner, last used, test status |
| 5. Project and Instruction Templates | Consolidation plan: shared rules moved into one imported file instead of copied |
| 6. Second Brain Recommendation | Compiled knowledge base schema: raw sources, maintained notes, schema file, weekly lint |
| 7. Skill and Automation Backlog | Sequenced backlog with build, merge and retire columns. Plugin scaffold for what is worth sharing |
| 8. Guardrails and Privacy Checklist | Hooks policy, grant table per agent, kill switch steps, supply chain review for third-party skills |
| 9. Metrics | Eval pass rates, automation run and failure counts, hours measured against baseline, cost where known |
| 10. Roadmap and Re-Audit Date | 30, 60 and 90 days, quarterly re-audit, canon change log |

## Portfolio questions

Experts rarely lack tools. They have too many. Ask of every skill, agent and automation:

1. When was it last used? Unused for 60 days goes on the retire list.
2. Does it have tests? No tests means it cannot be changed safely.
3. Does it duplicate another? Merge.
4. What does it cost to keep? Upkeep is a recurring task and belongs in the inventory with its own score.
5. Does a multi-agent setup beat a single agent on a measured task? If nobody measured, measure. If it does not, simplify.
6. Which rules exist in three places? Move them to one canonical file and generate or import the rest.

Score the maintenance work honestly. For many experts the best opportunity is retiring something.

## The compounding loop

Every cycle leaves the system better, in a way that can be pointed to:

1. **Plan.** Decide what "done" and "correct" mean before the work starts.
2. **Work.** Run it.
3. **Review.** An independent check against the plan.
4. **Compound.** Turn one lesson into a lasting artifact: a rule in the context file, a check in a skill, a new test case, a hook.

Record each change in a log with the date, the mistake that prompted it and the artifact changed. A month with no entry means the loop is not running.

## The 90-day plan

| When | Do |
| --- | --- |
| Days 1 to 30 | Retire and merge per the portfolio review. Add tests to the three most used skills. Install the send, publish and delete hook. Run the first lint on the knowledge base. |
| Day 30 | Scheduled re-audit produces a delta report. One lesson compounded. |
| Days 31 to 60 | Build the top backlog item with tests first. Add the independent reviewer to the highest-stakes workflow. Package shared skills as a plugin. |
| Days 61 to 90 | Measure multi-agent setups against a single-agent baseline. Cut what does not win. Publish what others can use. |
| Day 90 | Re-place. Propose canon changes upstream. |

## What this level deliberately leaves out

- No external action without an enforcing hook and a person's approval.
- No self-merging: the system proposes changes to its own canon and rules, and a person approves them.
- No new agent without a measured reason.
- No claim of time saved that has not been measured.

## Common problems at this level

| Problem | Fix |
| --- | --- |
| Skill sprawl, descriptions that overlap | Merge. Rewrite descriptions so each triggers on a distinct request. |
| Rules copied across files and drifting | One canonical source, generated or imported everywhere else, with a drift check |
| Context files past 200 lines | Split into imported files. Keep the top file a map. |
| Guardrails written as prose | Move the critical ones into hooks |
| Impressive orchestration, no baseline | Measure one agent doing the same job |
| Building instead of doing the paid work | Put the build time in the inventory and score it |

## Staying sharp

There is no level above this one. The person re-audits quarterly, keeps the change log, and contributes rubric improvements back. The risk at this level is no longer under-use. It is over-building, and losing the habit of doing the core work by hand often enough to recognise a wrong answer.
