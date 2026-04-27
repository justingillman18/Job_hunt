---
name: setup-profile
description: Build or refresh the user's job-search profile, target preferences, master CV evidence, constraints, and elevator pitch.
argument-hint: "[optional focus area]"
disable-model-invocation: true
---

# Setup Profile

Use this skill when the user wants to initialise or refresh their job-search workspace.

## Inputs to read

- `preferences/job_preferences.yaml` if it exists.
- `preferences/profile.md` if it exists.
- `preferences/cv_master.md` if it exists.
- `preferences/constraints.md` if it exists.
- `preferences/elevator_pitch.md` if it exists.
- Supporting questions: `resources/profile_questions.md`.

## Workflow

1. Inspect existing preference and profile files.
2. Identify missing high-value information.
3. Ask only the minimum necessary questions.
4. Create or update:
   - `preferences/job_preferences.yaml`
   - `preferences/profile.md`
   - `preferences/cv_master.md`
   - `preferences/constraints.md`
   - `preferences/elevator_pitch.md`
5. Summarize what changed.
6. List gaps that still need user input.

## Rules

- Do not invent missing experience.
- Keep master CV evidence broad and factual.
- Keep target preferences specific enough for job research.
- Separate hard constraints from preferences.
- Make the elevator pitch adaptable by audience.

## Output

Return:

- Files created or updated.
- Top target roles.
- Hard constraints.
- Strong differentiators.
- Missing information.
- Recommended next skill to run.
