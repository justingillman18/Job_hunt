---
name: research-jobs
description: Find, verify, rank, and record current job openings that match the user's target role, domain, location, work model, and constraints.
when_to_use: Use when the user asks to find jobs, research roles, build a job shortlist, identify target companies, or check whether roles are still open.
argument-hint: "[role/domain/location/work-model]"
context: fork
agent: job-researcher
effort: high
---

# Research Jobs

Research current job opportunities for: `$ARGUMENTS`.

## Read first

- `preferences/job_preferences.yaml`
- `preferences/profile.md`
- `preferences/cv_master.md`
- `preferences/constraints.md`
- `data/application_tracker.csv` if present
- Resources:
  - `resources/search_playbook.md`
  - `resources/source_quality.md`
  - `resources/fit_scoring.md`

## Research workflow

1. Convert the user's preferences into search criteria:
   - target titles
   - adjacent titles
   - seniority markers
   - domain keywords
   - excluded roles
   - location and work model
   - compensation or authorization constraints
2. Search across appropriate sources. Prefer official job pages and employer ATS pages.
3. Verify each role is open and still accepting applications where possible.
4. Extract core facts:
   - company
   - role title
   - source URL
   - date checked
   - location
   - work model
   - posted date or closing date if available
   - compensation if available
   - requirements
   - responsibilities
   - application method
5. Score each role using `resources/fit_scoring.md`.
6. Create a job dossier for each promising role in `data/jobs/` using `templates/job_record.md`.
7. Return a ranked shortlist with next actions.

## Output format

Return a table with:

- rank
- company
- role
- location or remote status
- fit score
- why it fits
- risks or gaps
- source
- date checked
- saved file
- next action

Then list roles rejected and why, especially if they violate hard constraints.

## Quality bar

- Do not include expired, clearly closed, or unverifiable roles as recommended applications.
- If a role looks promising but could not be verified, mark it as `needs-verification`.
- Do not scrape private or login-only content.
- Do not recommend roles already applied to unless the user asks for reapplication or follow-up strategy.
