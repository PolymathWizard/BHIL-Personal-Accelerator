# Working rules for agents in this repository

This file is for any coding agent working on the BHIL Personal Accelerator. `CLAUDE.md` imports it.

## What this repository is

A method (COMPASS), a Claude skill, a prompt set and stdlib-only analysis tools that audit how a person works and produce a level-appropriate AI implementation package. REF ACCEL-001.

## Canonical sources and derived files

Edit only canonical sources. Then run `python3 tools/build.py`.

| Canonical (edit) | Derived (never hand-edit) |
| --- | --- |
| `data/canon.json` | `skills/personal-accelerator/assets/canon.json`, `skills/personal-accelerator/references/00-canon.md`, `docs/reference/*.md`, the canon block in `docs/tools/leverage-finder.html` |
| `skills/personal-accelerator/references/05`, `07`, `08`, `09` | `docs/second-brain.md`, `docs/privacy.md`, `docs/evidence-tiers.md`, `docs/quick-wins.md` |
| `prompts/**` | `docs/prompts/**` |
| `examples/maya-week-log.csv`, `maya-tasks.csv`, `maya-placement.json`, `maya-package.md` | `examples/maya-inventory-draft.csv`, `maya-opportunities.md`, `maya-placement.md`, `docs/example-package.md` |
| `skills/personal-accelerator/**` | `dist/personal-accelerator.zip`, `dist/personal-accelerator.skill` (run `python3 tools/package_skill.py`) |

Derived files start with a banner naming their source.

## Before you finish any change

```bash
python3 tools/build.py
python3 tools/package_skill.py
python3 tools/dash_gate.py
python3 tools/validate.py
python3 tools/selftest.py
python3 tools/build.py --check
```

All must pass. If documentation changed, also run `mkdocs build --strict`.

## House rules

1. **No em dashes or en dashes** anywhere. Use a comma, a colon, a full stop or the word "to". The gate checks raw bytes.
2. **Python standard library only.** No pip dependencies in `tools/` or in the skill scripts. No network calls.
3. **Evidence discipline.** Factual claims about the world or about a person's work carry one of VERIFIED, CORROBORATED, STATED, UNCORROBORATED, INFERENCE. Vendor and author self-descriptions are STATED.
4. **Nothing reports "clean".** When a check finds nothing, report what was checked. Scans with no result say INCONCLUSIVE.
5. **Regression tests name their bugs.** Every test in `tools/selftest.py` has a docstring that starts with "Prevents".
6. **Plain language.** The reader may be new to AI. Explain a term the first time it appears. No promise wording: never "guaranteed", never a claimed time saving without the word estimate or the tag INFERENCE.
7. **Rules changes go through the canon.** A weight, band, gate or level change is an edit to `data/canon.json`, a version bump, a changelog entry and, if it changes a design decision, an ADR.
8. **Credit is consolidated** in `NOTICE.md`. No inline citation clutter in guide pages.
9. **Conventional commits** scoped to `accel`, for example `feat(accel): add calendar scan`.
10. **The skill stays small.** `SKILL.md` under 150 lines. Detail goes in `references/`, one level deep. Product-specific facts live only in `references/06-tools-by-tier.md`.

## Things an agent must not do here

- Read a user's files, mail or chat history outside what the consent table allows.
- Change scoring weights in the middle of an engagement.
- Add a script that writes outside the path the user gave with `--out`.
- Commit anything under `engagements/`. That folder is for local client work and is ignored by git.

## Where to start

`README.md` for the overview, `docs/method.md` for the pipeline, `skills/personal-accelerator/SKILL.md` for what the skill does, `tools/selftest.py` for the behaviours that must not regress.
