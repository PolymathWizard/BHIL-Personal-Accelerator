# Changelog

## Unreleased

- Learning-resource library in `docs/resources/`: a help page with start-here paths, the full library, a by-level and by-gap view, the public copy of the BHIL QUADRA report on the AI-at-work learning market (17 scored resources, every metric score, profiles, gaps and a 49-row directory), and a verification supplement with 37 verified additions, eight corrections and a could-not-verify list
- The build re-computes every QUADRA score from its metric values and weights and fails if a total does not reproduce
- New `resources` command and a tenth skill reference, so step P10 can recommend at most two resources for a person's level and biggest gap
- SG14, the QUADRA quadrant chart; `data/quadra-scores.csv` for reuse
- Six new regression tests (43 in total)

- Thirteen support graphics (SG01 to SG13) as PNG and SVG in `docs/assets/figures/`, in the BHIL Brand Guidelines v1.0 register, ten of them drawn from the canon or the worked example
- README rebuilt around the figures, with a jump list and a Getting help section
- `SUPPORT.md`, a Support page and a Figures page in the documentation, issue-form contact links and a label taxonomy
- Derived documentation pages now carry their figure, placed by `tools/build.py`
- Validator checks that every figure has an SVG pair, is catalogued and is used; one new regression test
- Removed the earlier single overview diagram
- Promo film in `docs/assets/promo/`: the full 2:15 cut, a 35-second short cut, and a GIF that opens the README and the documentation home page
- Package gate now compares archive contents instead of compressed bytes, which differ between zlib versions and failed the first CI run (37 tests in total)

## 0.1.0 (2026-12-11) DRAFT

First release. REF ACCEL-001.

- Canonical rules in `data/canon.json`: seven-dimension task rubric, five gates, four disposition bands, six-dimension maturity index, four levels, five evidence tiers, ten package sections
- The COMPASS method: seven phases, eleven prompts, four approval points
- Claude skill `personal-accelerator`: main file, ten reference pages, four level playbooks, package template, opportunity card, context file template
- Six stdlib-only analysis tools: place, timelog, folders, chats, score, check, behind one `accelerate.py` front door
- The Leverage Finder: a single offline web page that scores with the same rules
- Prompt set P01 to P11 for any chat assistant, a fifteen-minute quick start, and four prompt libraries by level
- A complete synthetic worked example with generated outputs
- Twelve eval scenarios, three per level (written, not yet run with users)
- Build, validate, dash gate, self-test (35 tests) and a deterministic skill packager
- CI: quality gate with drift and package checks, GitHub Pages publish
- MkDocs site with guide pages, generated reference pages and three ADRs
- Plugin and marketplace manifests for Claude Code

Not in this release: tuned weights from real engagements, graded eval results, a calendar or mail scanner, companion skills for skill drafting and scheduled re-audit, a branded document export of the package.
