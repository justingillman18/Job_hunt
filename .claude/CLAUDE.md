# Claude Code Project Instructions

This `.claude` folder contains reusable skills, specialist subagents, and scoped rules for a job-search workspace.

## Skill use

Use a skill when the user asks for a repeatable job-search workflow. The skill body should guide the work, and supporting files should be read only when needed.

## File discipline

- Save all durable outputs under `data/`.
- Use templates from `templates/`.
- Do not overwrite private user files without explaining what will change.
- Prefer editing existing records over creating duplicates.
- Record source URLs and date checked for job research.

## Evidence discipline

Always distinguish:

- Confirmed user evidence.
- Job requirement evidence.
- Inference or hypothesis.
- Missing evidence or risk.

## Approval discipline

Do not submit applications, send outreach, accept calendar invitations, or contact employers without explicit user approval.
