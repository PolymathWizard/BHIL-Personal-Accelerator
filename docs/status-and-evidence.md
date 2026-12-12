# Status and evidence

Version 0.1.0 is a draft. This page says what has been checked, what has not, and what each outside claim in this project rests on. Tags follow the [evidence tiers](evidence-tiers.md).

## What is checked in this release

| Item | Status | How it is checked |
| --- | --- | --- |
| Scoring arithmetic | VERIFIED | Regression tests for the scale ends, rounding, boundaries and every gate |
| Placement arithmetic | VERIFIED | Tests for self-report exclusion, the confidence rule and the floor at Beginner |
| Browser tool matches the command line | VERIFIED | A test runs both on the example tasks and compares score, disposition, gates and hours |
| Derived files match the canon | VERIFIED | Drift gate in CI |
| Chat scan does not print message bodies | VERIFIED | A test plants a marker string in a message and asserts it is absent from the report |
| Folder scan does not open files | VERIFIED | By construction: the code calls only directory listing and modified-time functions |
| Skill meets the format limits | VERIFIED | Validator checks name, description length, body length and that every referenced file exists |
| Worked example passes its own checker | VERIFIED | Test |
| Documentation links resolve | VERIFIED | Validator, plus a strict documentation build |
| QUADRA scores follow from their metric values and weights | VERIFIED | The build re-computes all 17 execution, vision and composite scores and every quadrant, and fails on a mismatch |

## What is not yet checked

| Item | Status | What would settle it |
| --- | --- | --- |
| Rubric weights | INFERENCE | Reasoned defaults. Tune after ten real runs by comparing predicted hours with measured hours. |
| Time-saved shares (90, 60 and 30 percent) | INFERENCE | Planning assumptions. Replace with measured medians from re-audits. |
| Level bands and the one-level-down rule | INFERENCE | Compare placements with how people actually get on with their packages after 30 days. |
| The skill running end to end with real users | UNCORROBORATED | Run the scenarios in `evals/` against a no-skill baseline and record pass rates. |
| Skill triggering on natural requests | UNCORROBORATED | Test at least ten phrasings, including ones that should not trigger. |
| Chat export reader on real exports | UNCORROBORATED | Tested on synthetic fixtures only. Layouts differ and change. |
| Plugin manifest fields | UNCORROBORATED | Written from documentation as understood at build time. Install it in a current Claude Code and confirm. |
| Addresses, prices and dates in the resource library | Mixed, tagged per entry | 37 additions were confirmed on 12 December 2026, most from search results that quoted the primary page. 13 addresses from the report and about 60 named candidates were not confirmed. See the verification supplement. |
| Level and area assigned to each learning resource | INFERENCE | BHIL judgment. Compare with what people report after using a resource. |
| Claims about product features in the tools reference | STATED | Vendor documentation, which changes. Re-verify at each release. |

Nothing here has been validated as improving outcomes for a group of users. The project does not claim that it has.

## What the outside claims rest on

Sources are credited in `NOTICE.md` in the repository.

| Claim used in this project | Tag | Note |
| --- | --- | --- |
| In a field experiment with consultants, people using AI on tasks it handled well finished more tasks, faster and at higher quality | VERIFIED | Published working paper and a later peer-reviewed version. The two report different sizes for the quality gain, so this project cites the direction and not a figure. |
| On a task outside what the AI handled well, people using it were less likely to reach the correct answer | VERIFIED | Same study. Basis for gate G2 and the weight on checkability. |
| A follow-up study described three ways of working (blending AI throughout, dividing work with it, handing whole workflows over), and those who handed over whole workflows built neither subject skill nor AI skill | CORROBORATED | Working paper plus independent write-ups. Basis for gate G3 and the self-automation flag. |
| A published fluency framework names four competencies: delegation, description, discernment, diligence | CORROBORATED | Authors' framework, widely summarised. This project borrows the four names and adds two dimensions of its own. Level descriptions and weights here are BHIL's. |
| One usage study found that people use a chat assistant for working together on tasks about as often as for handing tasks off | VERIFIED | Vendor's own research reports on its own product. Shares move between reports, so no figure is used. |
| An operator's published hiring rubric draws the line between basic and capable AI use at repeatable systems, as opposed to one-off prompts | CORROBORATED | Company blog plus independent write-ups. Basis for the Beginner to Intermediate graduation criteria. |
| "Compound engineering" adds a step that turns each lesson into a reusable rule or check | STATED | The originating company's description of its own practice. Basis for P11. |
| The collector's fallacy: saving information is mistaken for knowing it | CORROBORATED | A named idea in personal knowledge management writing since 2014. |
| Classic second-brain methods (PARA, CODE, Zettelkasten and others) | STATED | Authors' descriptions of their own methods. No controlled test of any as a whole was found. |
| The "LLM wiki" pattern: raw sources, AI-maintained notes, a schema file | VERIFIED that it was published, STATED as to results | A public write-up from 2026 and practitioner repositories built on it. |
| Agent Skills are folders with a main file whose name and description are always loaded and whose body loads when triggered | VERIFIED | Vendor documentation. The limits enforced by the validator come from the same guidance. |
| A cross-tool context file convention named `AGENTS.md` is read by many coding agents | VERIFIED | Foundation and vendor announcements. |
| Several agent tools read skills from a shared folder convention | CORROBORATED | Secondary sources. Confirm for your tool. |

## Known limits

- **One person at a time.** The method places and plans for an individual. Team use means running it per person.
- **Self-serve placement is always Low confidence.** Without someone looking at artifacts, everything is STATED.
- **Durations are the weak number.** Files and calendars show how often. Only a log shows how long.
- **The frontier moves.** A task marked Keep human today may not be next quarter. That is why Keep human rows are revisited quarterly, and why product specifics are confined to one reference file.
- **A high score is a reason to try, not a result.** The package says so, and the re-audit replaces estimates with measurements.

## Open questions

Each will be settled by evidence, not by preference.

| Question | Settling criterion |
| --- | --- |
| Should context carry more weight than 10? | If, across ten runs, low-context tasks fail more often than their scores predict |
| Should the Automate band start at 80 or 75? | If measured time kept on tasks scoring 75 to 79 is at or under 20 percent |
| Is one level down the right response to Low confidence? | If people placed one level down ask for more within 30 days more often than they stall |
| Should durations from memory be discounted automatically? | If logged minutes differ from stated minutes by more than a quarter, in a consistent direction |
