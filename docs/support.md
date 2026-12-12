# Getting help

![Five kinds of problem, and where each one goes](assets/figures/png/SG13_support-routing.png)

## First, try these

1. **The troubleshooting table** in [getting started](getting-started.md#if-something-does-not-work). It covers the skill not starting, a rejected zip, scripts that cannot run and a ranking that looks wrong.
2. **The FAQ** in [questions people ask](faq.md).
3. **The worked example.** Run the commands on the [analysis tools](analysis-tools.md#try-them-on-the-example) page. If the example gives the documented results on your machine, the tools are working and the question is about your inputs.

## Then pick the right door

| You have | Use | Bring | What happens next |
| --- | --- | --- | --- |
| Something wrong or out of date | The **Correction** issue form | Where it is, and a dated source | The canonical source file is corrected and derived files are rebuilt |
| A score or a level that looks wrong | The **Rubric challenge** issue form | The inputs and the arithmetic line from `accelerate.py score` or `place` | It is checked against the canon. A rules change needs evidence, a version bump and a changelog entry |
| A quick win, a prompt or a tool idea | The **Suggestion** issue form | Which level it is for, and whether you have tried it | It is triaged against the level playbooks |
| A way the tools could expose someone's data | A **private security advisory**. See `SECURITY.md` in the repository | What you ran and a synthetic file that reproduces it | A fix and a regression test that names the bug |
| A workshop, a team run or an advisory question | [barryhurd.com](https://barryhurd.com) | | |

Blank issues are switched off so that every report arrives with what is needed to act on it.

## What to include in any report

- The command or prompt you ran, and what you expected.
- The output, including the version line that starts "Rules: BHIL Personal Accelerator canon".
- Your Python version for tool problems, or the assistant and plan for skill problems.
- **Never real personal, client or employer data.** Rebuild the problem with invented tasks. Three rows are usually enough.

## How reports are labelled

| Label | Meaning |
| --- | --- |
| `type:correction` | A factual or documentation error |
| `type:rubric` | A challenge to a weight, band, gate or level |
| `type:suggestion` | A new quick win, prompt, tool or playbook improvement |
| `status:triage` | Not yet reviewed |
| `status:needs-evidence` | Plausible, and waiting on a source, a case or a measurement |
| `status:accepted` | Agreed. A change is planned |
| `status:wontfix` | Declined, with the reason recorded |

## What a fix has to pass

Every accepted change goes through the same gates before it is merged: the dash gate, the validator, the self-test, the drift gate, the package gate and a strict documentation build. A rules change also moves the worked example on purpose, or the self-test fails. See `CONTRIBUTING.md` in the repository.

## What support does not cover

This is an open project maintained alongside client work. There is no guaranteed response time. Questions about your own AI tool's menus, plans and limits are best answered by that tool's help pages, because they change faster than this repository can follow.
