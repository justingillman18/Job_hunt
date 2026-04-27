---
name: application-tracker
description: Add, update, review, and clean the user's application tracker, including statuses, next actions, follow-ups, interviews, and outcomes.
argument-hint: "[add|update|review|next-actions|stale|summary] [details]"
disable-model-invocation: true
allowed-tools: Read Glob Grep Write Edit Bash(python3 *) Bash(python *)
---

# Application Tracker

Use this skill when the user wants to record or review job-search progress.

## Files

- Tracker CSV: `data/application_tracker.csv`
- Application records: `data/applications/`
- Job dossiers: `data/jobs/`
- Status model: `resources/status_model.md`
- Helper script: `scripts/update_tracker.py`

## Common commands

- `/application-tracker add "Company" "Role"`
- `/application-tracker update "Company" "Role" "interview"`
- `/application-tracker review`
- `/application-tracker next-actions`
- `/application-tracker stale`
- `/application-tracker summary`

## Workflow

1. Read the tracker and relevant job or application records.
2. If the tracker does not exist, create it from `data/application_tracker.template.csv` or run:

   ```bash
   python3 .claude/skills/application-tracker/scripts/update_tracker.py init
   ```

3. Apply the requested change.
4. Create or update the application record in `data/applications/` if useful.
5. Return a concise summary with file paths and next actions.

## Rules

- Every tracked role needs a status.
- Every active role should have a next action or a reason it is waiting.
- Never delete old applications. Mark status instead.
- Use ISO dates.
- Ask for missing details only when required to avoid corrupt data.
- Do not send follow-ups without explicit approval.

## Statuses

Use `resources/status_model.md`.

## Output

Return:

- updated tracker rows or summary
- files changed
- next actions
- stale or risky items
