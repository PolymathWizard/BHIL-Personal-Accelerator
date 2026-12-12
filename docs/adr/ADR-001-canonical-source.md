# ADR-001: One canonical source for the rules

**Status:** Accepted. **Date:** 2026-12-11.

## Context

The scoring rules appear in many places: the skill's reference page, the command line tools, the browser page, the documentation and the worked example. If each copy is edited by hand, they drift. A person could then get one ranking from the skill and another from the browser page, and trust in the method would be gone.

## Decision

`data/canon.json` is the single source of truth for every weight, band, gate, level and evidence tier. `tools/build.py` generates:

- the skill's copy of the canon and its `00-canon.md` reference page
- the rubric, levels and prompt set pages in the documentation
- the rules embedded in the Leverage Finder page
- the worked example's scored outputs

A drift gate (`tools/build.py --check`) fails CI when any generated file differs from what the source would produce. Generated files carry a banner naming their source.

The skill needs its own copy because a skill is uploaded as a self-contained folder. That copy is generated, never edited.

## Consequences

- A rules change is one edit, one rebuild and one version bump.
- The browser page's scoring logic is still written twice, in Python and in JavaScript. A test runs both on the example tasks and compares results. That covers the logic. The data is shared.
- The chat-only prompts restate the weights in plain text, because a chat has no file to read. The validator checks that P01 names every dimension with its current weight.

## Open question

Should the chat-only prompts be generated from the canon as well, instead of being checked against it? Settling criterion: the first time a canon change requires editing more than two prompt files by hand.
