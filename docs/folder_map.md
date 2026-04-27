# Folder Map

```text
job-hunt-claude-kit/
├── README.md
├── SYSTEM_PROMPT.md
├── CLAUDE.md
├── .claude/
│   ├── CLAUDE.md
│   ├── settings.json
│   ├── agents/
│   ├── rules/
│   └── skills/
├── data/
│   ├── application_tracker.template.csv
│   ├── applications/
│   ├── jobs/
│   ├── interviews/
│   ├── networking/
│   ├── resumes/
│   ├── cover_letters/
│   ├── company_research/
│   └── reports/
├── preferences/
├── templates/
├── docs/
└── scripts/
```

## `.claude/skills/`

Reusable workflows. Each skill has a `SKILL.md` entrypoint and may include supporting resources or scripts.

## `.claude/agents/`

Specialist subagents used by skills for focused work.

## `.claude/rules/`

Scoped rules for evidence, privacy, and file naming.

## `preferences/`

User-editable source-of-truth files for preferences, profile, constraints, and master CV evidence.

## `data/`

Private generated records and outputs.

## `templates/`

Document templates used by the skills.

## `scripts/`

Python and shell helpers.
