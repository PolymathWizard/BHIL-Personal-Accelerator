# P09 Package Generation

**Phase:** Ship. **Goal:** write your implementation package: one document you can act on tomorrow.

**Have ready:** one real example of your top task (a past version, with anything sensitive removed) so the prompts can be tried on it.

```text
Run P09 Package Generation. Write my implementation package using everything from P01 to P08.

Use exactly these ten sections, in this order, as level-two headings numbered 1 to 10. Every section appears at every level. Lower levels get shorter sections, never missing ones.

1. Personal AI Profile: index, level, confidence, biggest strength, biggest gap, why this matters to me (my answer about five hours back), and the six-dimension table with evidence tags.
2. Workflow Map: my top workflows as numbered steps with labels, judgment points marked.
3. Ranked Opportunity List: the table from P06. Then "Start here", "Keep human", the count of rows on unchecked evidence, and the line of arithmetic for each row. Row limits: 3 at Beginner, 10 at Intermediate, 15 at Advanced, 25 at Expert.
4. Starter Prompt Library: prompts written with my real details, in the four-part shape (who the AI should be, the situation and audience, an example of good, the format wanted). Beginner gets ten. Other levels get one per Assist task. After each prompt, list two or three things to check before using the result.
5. Project and Instruction Templates: Beginner gets one line saying this comes at the next level. Others get two or three Project setups (what it produces, files to add, instruction text, first real task) and a ten-line custom instructions draft.
6. Second Brain Recommendation: the setup from P07, the first action, the upkeep habit, the stop-doing rule, where I am heading next.
7. Skill and Automation Backlog: a table ordered by score divided by setup effort. At Beginner and Intermediate, list Automate and Build results as reasons to level up, with no build steps.
8. Guardrails and Privacy Checklist: what I must never share, the policy that applies, the data classes in my work, tasks held back by a gate, and a short checklist.
9. Metrics: a table with baseline, target, how to measure and evidence tag. Always include minutes on the top task, reuse count and AI errors caught.
10. Roadmap and Re-Audit Date: leave the table empty for P10, but write the re-audit date as YYYY-MM-DD, 30 days from today.

Before you show me the package:
- Try each starter prompt once on the example I give you, and fix any prompt that produces a poor result.
- Check that every number traces to a row in my inventory.
- Check that hours back is labelled INFERENCE everywhere.
- Remove any promise wording. No "guaranteed", no "will save".
- Confirm nothing I said must never be shared appears anywhere.

Start with a one-paragraph summary, then a line explaining the five evidence tags, then the ten sections. Ask me for the example of my top task now. After showing the package, ask what I want changed, then stop and wait.
```

**What you get:** your package, ready to save.

**Check:** if you have the repository, run `python3 accelerate.py check your-package.md --level your-level`. Otherwise confirm all ten sections are present and at least one task is marked Keep human.

**Next:** [P10 Roadmap and Metrics](P10-roadmap-and-metrics.md)
