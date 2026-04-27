# Job Hunt Claude Kit

A complete Claude Code workspace for running a serious, evidence-driven job search. It gives Claude a durable folder structure, reusable skills, specialist subagents, templates, and tracking scripts for finding jobs, tailoring applications, preparing for interviews, and managing the full application journey.

## What this includes

- A customizable system prompt in `SYSTEM_PROMPT.md` for your career goals, tone, constraints, and job-search rules.
- Project instructions in `CLAUDE.md` and `.claude/CLAUDE.md` so Claude Code knows how to work inside this workspace.
- Claude Skills under `.claude/skills/` for repeatable workflows:
  - `/setup-profile`
  - `/research-jobs`
  - `/ingest-job-description`
  - `/tailor-cv`
  - `/generate-cover-letter`
  - `/interview-training`
  - `/application-tracker`
  - `/networking-outreach`
  - `/weekly-job-search-review`
- Specialist subagents under `.claude/agents/` for research, CV tailoring, interview coaching, and application operations.
- A private data system under `data/` with templates for jobs, applications, interviews, networking, resumes, cover letters, reports, and company research.
- Python helper scripts for bootstrapping, validating the kit, and updating the application tracker.

## Quick start

1. Unzip the folder and open it in your terminal.

   ```bash
   cd job-hunt-claude-kit
   ```

2. Create your editable private files from templates.

   ```bash
   python3 scripts/bootstrap.py
   ```

3. Edit these files first:

   ```text
   SYSTEM_PROMPT.md
   preferences/job_preferences.yaml
   preferences/profile.md
   preferences/cv_master.md
   preferences/constraints.md
   preferences/elevator_pitch.md
   ```

4. Start Claude Code from the project root.

   ```bash
   claude
   ```

   Or use the launcher if you want Claude Code to append the custom system prompt each session:

   ```bash
   ./scripts/launch_with_system_prompt.sh
   ```

   Windows PowerShell:

   ```powershell
   ./scripts/launch_with_system_prompt.ps1
   ```

5. Ask Claude:

   ```text
   What skills are available?
   ```

6. Start the workflow:

   ```text
   /setup-profile
   /research-jobs "Senior product manager, Sydney or remote, AI products"
   /ingest-job-description @data/jobs/example-job.md
   /tailor-cv @data/jobs/example-job.md
   /interview-training @data/jobs/example-job.md
   /application-tracker add "ExampleCo" "Senior Product Manager"
   /weekly-job-search-review
   ```

## Recommended operating rhythm

Use this kit like a job-search command center:

1. Keep your master evidence in `preferences/cv_master.md`.
2. Keep your preferences current in `preferences/job_preferences.yaml`.
3. Use `/research-jobs` to find and rank roles.
4. Use `/ingest-job-description` for each role you care about.
5. Use `/tailor-cv` and `/generate-cover-letter` to create application materials.
6. Use `/application-tracker` after every action.
7. Use `/interview-training` when you get interviews or screens.
8. Use `/weekly-job-search-review` to review pipeline health and next actions.

## Privacy model

Generated private data is gitignored by default. The templates are safe to commit, but your live files are not. Review `.gitignore` before using version control.

Claude should never invent experience, credentials, metrics, compensation, eligibility, references, or employment history. The skills are written to use only evidence from your master CV, profile, job records, and user-provided facts. If evidence is missing, Claude should flag the gap and ask for the truth or suggest a truthful alternative.

## Folder map

See `docs/folder_map.md` for the full layout and how each folder should be used.

## Validation

Run this after editing or moving files:

```bash
python3 scripts/validate_project.py
```
