# ADR-003: One skill that routes by level

**Status:** Accepted. **Date:** 2026-12-11.

## Context

The Accelerator serves four levels with different tools and different amounts of output. That could be packaged as four separate skills or as one skill that routes.

## Decision

Ship one skill. The main file holds only the non-negotiables and the pipeline. After placement, the skill loads exactly one of four level playbooks from its reference files. The rubric is identical at every level.

## Why

- **Comparable scores.** A person who moves from Beginner to Intermediate keeps the same scale. With four skills the rubric would exist four times and drift.
- **Progressive disclosure.** Reference files load only when the instructions call for them, so a Beginner session never loads the Expert playbook. One skill costs no more context than a single-level skill would.
- **One trigger.** A tool chooses among skills by their descriptions. Four similar descriptions would compete. Nobody new to AI should have to decide which level's skill to invoke before being placed.
- **One install.** Important for people who are not power users.

## Consequences

- The main file must stay short. The validator caps it and checks that every reference file is mentioned.
- Product-specific facts are confined to one reference file, so a change in a vendor's features means editing one page.
- Expert build helpers (a skill drafter, a scheduled re-audit) are candidates for companion skills later, because they trigger on different requests. They are not in this release.

## Alternatives considered

- **Four skills.** Rejected for the reasons above.
- **A plugin with subagents per level.** Heavier to install, and assumes a tool that most Beginners do not have.
- **Prompts only, no skill.** Kept as a parallel path in `prompts/`, since it needs no install. Arithmetic is less reliable without scripts, which is why the skill exists.
