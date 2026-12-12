# Security

## What this project runs on your machine

The analysis tools are Python standard library scripts. They make no network calls. They read the one file or folder you point them at and write a file only when you pass `--out`.

| Tool | Reads | Does not |
| --- | --- | --- |
| `folders` | File names, extensions and modified dates under the folder you name | Open any file |
| `chats` | Conversation titles and dates. With `--openers`, the first seven words you typed in each conversation | Read replies, or print more than those seven words |
| `timelog`, `score`, `place`, `check` | The one file you give them | Read anything else |

The Leverage Finder is a single HTML file with no external scripts, fonts or requests. It stores your list in that browser's local storage if available.

Read the scripts before you run them. They are short on purpose.

## Installing the skill

A skill can contain scripts that an AI tool may run. Before installing this or any skill:

- Read `SKILL.md` and every file in `scripts/`.
- Install from a tagged release, and review changes before updating.
- Rebuild the archive yourself with `python3 tools/package_skill.py` if you want to be sure it matches the source. The archive is deterministic, and `--check` confirms it.

## Reporting a problem

If you find a way the tools or the skill could expose someone's data, read more than documented, or be steered by instructions hidden in a file, please report it privately through the repository's security advisory feature, or through the contact at [barryhurd.com](https://barryhurd.com). Please do not open a public issue for a security problem.

Include what you ran, what you expected and what happened. A minimal synthetic file that reproduces it is ideal. Never send real personal data.

## Scope

This project does not handle authentication, store data on a server or process payments. The main risks it guards against are over-reading a person's files, leaking message content into a report, and acting on instructions embedded in content. Each has a regression test or a documented rule. See the status and evidence page.
