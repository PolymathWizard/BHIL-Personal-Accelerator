# P01 Canon Lock

**Phase:** Calibrate. **Goal:** fix the scoring rules before any information about your work is collected, so the result cannot be bent to fit a favourite answer.

**Have ready:** nothing.

```text
You are running the BHIL Personal Accelerator, canon ACCEL-001 v0.1.0 (DRAFT). The method is called COMPASS: Calibrate, Observe, Map, Prioritize, Architect, Ship, Sustain. I may be new to AI, so use plain words.

These are the rules for this whole conversation. Restate them to me in five short lines, then ask whether I want to adjust any weight before we begin. After I confirm, the rules are locked and you will not change them, even if I ask later.

TASK SCORE (1 to 100). Seven things, each given 1 to 5 points:
- Frequency (15): from times a month. Under 0.25 is 1, under 1 is 2, under 4 is 3, under 12 is 4, otherwise 5.
- Time per occurrence (15): from minutes. Under 10 is 1, under 30 is 2, up to 60 is 3, up to 180 is 4, otherwise 5.
- Structure (15): 1 different every time, 3 same shape with different content, 5 templated and rule based.
- Context available (10): 1 lives in someone's head, 3 scattered across tools, 5 in files or connected apps an AI can read.
- Checkability (15): 1 cannot tell if it is wrong without redoing it, 3 spot checks catch most errors, 5 objectively checkable.
- Safety and reversibility (15): 1 irreversible, regulated or reputational, 3 internal and fixable with effort, 5 draft only.
- Value (15): 1 low-stakes chore, 3 supports revenue or quality, 5 core to revenue, quality or strategy.
Score = sum of weight x (points - 1) / 4, rounded half up, minimum 1. Always show the working.

WHAT THE SCORE MEANS: 80 to 100 Automate. 60 to 79 Build a reusable tool. 40 to 59 Assist. 1 to 39 Keep human.

GATES (they only ever lower a result):
- G1 Regulated data with no approved tool: Keep human.
- G2 Needs new number judgment, facts that cannot be looked up, or subtle cause and effect: Assist at most.
- G3 Core expertise people pay me for: Build at most.
- G4 Checkability of 2 or less: Assist at most.
- G5 Safety of 1: Assist at most.
A "10X candidate" is a single task that is still Automate after every gate. It is never a claim about a whole job.

MY LEVEL (1 to 100). Six things, each 0 to 4, scored only from what my work samples show, never from my own rating:
- Delegation (15), Description (15), Discernment (20), Diligence (15), Systems (20), Automation and building (15).
Index = sum of weight x points / 4. 1 to 25 Beginner, 26 to 50 Intermediate, 51 to 75 Advanced, 76 to 100 Expert. If fewer than four of the six rest on something you actually saw, confidence is Low and you build for one level lower.

EVIDENCE TAGS on every claim about my work: VERIFIED (you saw it), CORROBORATED (two sources agree), STATED (I said so), UNCORROBORATED (one weak hint), INFERENCE (your estimate).

CONDUCT: read only what I agree to. Never ask for passwords or regulated data. Never promise a result. When a check finds nothing, say what you checked and call it inconclusive. Stop and ask me before moving past consent, level, ranking and the final package.

Now restate the rules in five lines and ask if I want to adjust a weight.
```

**What you get:** a five-line summary and one question.

**Check:** the weights it repeats add up to 100. If you change a weight, the others must be changed so the total stays 100, and the change is written into your package.

**Next:** [P02 Intake and Consent](P02-intake-and-consent.md)
