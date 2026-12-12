@AGENTS.md

## Claude-specific notes

- The skill in `skills/personal-accelerator/` is also exposed as a plugin through `.claude-plugin/`. Confirm the manifest fields against your installed Claude Code version before publishing a release.
- When running the skill's Expert playbook here, give the red-team pass to a subagent with read-only tools and no access to the scoring conversation.
- Local engagement files belong in `engagements/`, which git ignores.
