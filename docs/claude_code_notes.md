# Claude Code Notes

## Skills

Each skill lives in:

```text
.claude/skills/<skill-name>/SKILL.md
```

The `description` tells Claude when to use the skill. The Markdown body contains the workflow. Supporting files sit beside `SKILL.md` and are read when needed.

## Project instructions

Claude Code reads project instructions from `CLAUDE.md` and `.claude/CLAUDE.md`. Keep these concise and durable.

## System prompt launcher

For a stronger custom system prompt, edit `SYSTEM_PROMPT.md` and launch Claude Code with:

```bash
./scripts/launch_with_system_prompt.sh
```

This passes the file through `--append-system-prompt`.

## Settings

Project settings live in `.claude/settings.json`. Local overrides should go in `.claude/settings.local.json`, which is gitignored.

## Validation

Run:

```bash
python3 scripts/validate_project.py
```
