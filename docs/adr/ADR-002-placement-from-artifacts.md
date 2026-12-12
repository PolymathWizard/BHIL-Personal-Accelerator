# ADR-002: Place people from artifacts, not from self-rating

**Status:** Accepted. **Date:** 2026-12-11.

## Context

The package a person receives depends on their level. Place someone too high and they get tools they will not maintain. Place them too low and they get advice they have outgrown. The obvious way to place someone is to ask them, and it is unreliable: people misjudge their own fluency in both directions, and an assistant asked to assess a person tends to agree with how they describe themselves.

## Decision

1. The maturity index counts only **observed** scores: what a work sample or an artifact shows.
2. The person's own rating is recorded as STATED and displayed beside the observed score. It is never added to the index.
3. Each dimension carries an evidence tag. Confidence is High when at least four of six dimensions rest on VERIFIED or CORROBORATED evidence.
4. When confidence is Low, the working level is one below the computed level. A person may choose a lower level. They may not choose a higher one without showing an artifact.
5. A flag is raised when automation is high and checking is low.

## Consequences

- Self-serve placement in the terminal is always Low confidence, because nothing has been seen. The tool says so and builds one level down.
- A session needs three work samples. For someone with none, the assistant does one small real task with them and observes.
- Showing the two numbers side by side is useful in itself. The gap is often the most interesting line in the profile.

## Alternatives considered

- **Self-assessment quiz only.** Fast, and unreliable in the way described above.
- **Knowledge test.** Tests vocabulary, not practice. Someone can define every term and have no reusable setup.
- **No levels, one package for everyone.** Overwhelms beginners and bores experts.

## Open question

Is one level down the right size of correction? Settling criterion is recorded on the status and evidence page.
