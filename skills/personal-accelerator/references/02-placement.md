# P03 Level Placement

Place the person from what their work shows, not from how confident they sound. People misjudge their own fluency in both directions, and an AI asked to rate a person tends to agree with them. The index therefore counts only observed scores.

## Ask for three work samples

1. **A request.** The last real prompt they wrote, pasted as typed.
2. **A result.** What they did with an AI answer: the edited version, or a description of the edits.
3. **Something reused.** A saved prompt, custom instructions, a Project, a template, a skill, an automation. "Nothing" is a valid answer.

If they have none, ask them to do one small real task with you now and watch how they brief it and check it. That is a VERIFIED sample.

## Score six dimensions from 0 to 4

The level descriptions and weights are in `references/00-canon.md`. For each dimension record two numbers:

- **observed**: what a sample or artifact shows. This is the only number that counts.
- **stated**: the person's own rating. Recorded, shown beside the observed score, never added.

| Dimension | Where to look |
| --- | --- |
| Delegation | Intake answers 2, 5, 8. Is there a deliberate list of what goes to AI and what does not? |
| Description | Sample 1. Does the request carry role, context, an example and an output format? |
| Discernment | Sample 2 and intake answer 9. Is there a real catch, a checklist, a source check? |
| Diligence | Intake answer 8. Do they know the policy? Is it written anywhere? |
| Systems | Sample 3 and intake answer 7. Projects, context files, a notes system actually in use? |
| Automation and building | Sample 3. Anything that runs without retyping the request? |

Evidence tag for each dimension:

| Tag | Use when |
| --- | --- |
| VERIFIED | You saw the artifact in this session. |
| CORROBORATED | Two separate things agree, for example a settings screen and a log. |
| STATED | The person described it and you did not see it. |
| UNCORROBORATED | One weak hint. |
| INFERENCE | You concluded it from other answers. Say from which. |

A score of 0 can be VERIFIED too: an empty settings screen is evidence.

## Compute

Fill `assets/placement-template.json` and run:

```bash
python3 scripts/placement.py answers.json
```

By hand: multiply each observed score by its weight, divide by 4, add the six results, round half up, floor at 1. Index bands: 1 to 25 Beginner, 26 to 50 Intermediate, 51 to 75 Advanced, 76 to 100 Expert.

## Confidence and the working level

Confidence is High when at least four of the six dimensions rest on VERIFIED or CORROBORATED evidence. Otherwise it is Low, and the working level is one below the computed level. Say this plainly:

> "Your answers put you at Advanced. I have only seen evidence for two of the six areas, so I will build an Intermediate package. Show me a skill or a scheduled task you run and I will re-place you."

Building one level low costs the person little. Building one level high hands them tools they will not maintain.

## The self-automation flag

When Automation is 3 or 4 and Discernment is 0 or 1, raise the flag. Research on consultants found that people who handed whole workflows to AI without staying involved built neither subject skill nor AI skill (CORROBORATED, see the credits file in the repository). The package for a flagged person leads with checking habits and adds no new automation in the first 30 days.

## Borderline cases

- **Index within 3 points of a boundary:** say so, and let the person choose the lower level if they prefer less setup.
- **Strong builder, weak checker (high Automation, low Discernment):** place by index, raise the flag, weight the roadmap toward review steps.
- **Expert in one tool, beginner elsewhere:** place by index. Note the strength in the profile. The package uses the tool they know.
- **Team lead answering for a team:** this skill places one person. Run it per person, or use the lowest level in the group for shared recommendations.

## Output of this step

Show the table from `scripts/placement.py`: index, computed level, confidence, working level, biggest gap, any flag. Ask the person to confirm the working level. They may choose a lower level. They may not choose a higher one without showing an artifact. Stop until they answer, then load only the matching level playbook.
