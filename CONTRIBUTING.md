# Contributing

Corrections, rubric challenges and new quick wins are welcome. This project cares more about being right than about being large.

## The quickest ways to help

| You have | Do this |
| --- | --- |
| Found something wrong or out of date | Open a **Correction** issue with where it is and a source |
| A case where the scoring gave a result you think is wrong | Open a **Rubric challenge** issue with the inputs and the arithmetic line |
| A quick win, a prompt or a tool idea | Open a **Suggestion** issue and say which level it is for |
| Run the eval scenarios | Share pass rates for baseline and skill, with the date and the tool version |

Product features change often. A correction with a dated source is the most useful contribution there is.

## Making a change

1. Edit **canonical sources only**. The table in `AGENTS.md` lists which files are canonical and which are generated.
2. Rebuild and repackage:

    ```bash
    python3 tools/build.py
    python3 tools/package_skill.py
    ```

3. Run the gates:

    ```bash
    python3 tools/dash_gate.py
    python3 tools/validate.py
    python3 tools/selftest.py
    python3 tools/build.py --check
    ```

4. If documentation changed: `pip install mkdocs-material && mkdocs build --strict`.
5. Open a pull request using the template.

## Standards

- **No em dashes or en dashes.** The gate checks raw bytes.
- **Python standard library only**, and no network calls, in `tools/` and in the skill scripts.
- **Evidence tags** on factual claims: VERIFIED, CORROBORATED, STATED, UNCORROBORATED, INFERENCE. What a vendor or an author says about their own work is STATED.
- **Plain language.** Write for someone new to AI. No promise wording.
- **Tests name their bugs.** A new test has a docstring that starts with "Prevents".
- **Credit goes in `NOTICE.md`**, in one place.
- **Content pages** aim for 60 to 300 lines. Reference files in the skill over 100 lines need a Contents section.
- **Commits** follow conventional commits scoped to `accel`.

## Changing the rules

A change to a weight, band, gate or level needs:

1. An edit to `data/canon.json` and a version bump in `meta.version` (and in the skill's frontmatter and the plugin manifests).
2. A changelog entry saying what changed and why.
3. Evidence: measured results from real runs are strongest. Say what your case rests on.
4. An ADR if it changes a design decision.

The self-test pins the worked example's results, so a rules change that moves the example will fail until the example and its documentation are updated on purpose.

## Privacy

Never include real personal, client or employer data in an issue, a pull request or an example. Use invented cases. Local engagement work belongs in `engagements/`, which git ignores.

## Licence

By contributing you agree that code is released under MIT and content under CC BY 4.0, as described in `LICENSE` and `LICENSE-CONTENT.md`.
