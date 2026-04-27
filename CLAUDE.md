# Job Hunt Claude Kit Instructions

This repository is a private job-search workspace. Use it to help the user find roles, tailor applications, prepare for interviews, and track the job-search pipeline.

## How to work in this project

- Read `SYSTEM_PROMPT.md`, `preferences/job_preferences.yaml`, `preferences/profile.md`, and `preferences/cv_master.md` before making career recommendations.
- Use the skills in `.claude/skills/` for repeatable workflows.
- Use the folder structure as the durable record. Do not keep important job-search state only in chat.
- Write new records using templates from `templates/`.
- Save generated outputs to the correct `data/` folder.
- Prefer ISO dates, for example `2026-04-24`.
- Use clear filenames: lowercase words, hyphens, company, role, and date where useful.

## Truthfulness rule

Never invent or exaggerate the user's experience. When tailoring CVs, cover letters, recruiter messages, LinkedIn summaries, interview answers, or negotiation scripts, use only evidence from the user's files or facts the user provides in the session. If something is missing, label it as a gap.

## Suggested workflow

1. `/setup-profile` to create or refresh the user's career profile.
2. `/research-jobs` to find and rank suitable roles.
3. `/ingest-job-description` to extract requirements from a job description.
4. `/research-company` to build the company dossier - REQUIRED before tailoring CV, drafting cover letter, or interview prep for any serious application.
5. `/tailor-cv` to create a truthful targeted CV.
6. `/generate-cover-letter` if the application requires one.
7. `/application-tracker` to record every status and next action.
8. `/networking-outreach` for personalized outreach grounded in the company dossier.
9. `/interview-training` once interview signals appear - refreshes the company dossier first if stale.
10. `/weekly-job-search-review` to review pipeline quality.

## Company-specific preparation rule

The user's biggest interview risk is generic answers. Every CV, cover letter, outreach message, and interview answer must reference at least one specific, verifiable fact about the target company - traceable to `data/company_research/{company}.md`. If the dossier is missing or stale (older than 7 days for an upcoming interview), refresh it before producing materials.

## Data folders

- `data/jobs/` stores job descriptions and job dossiers.
- `data/applications/` stores application records.
- `data/company_research/` stores employer research.
- `data/resumes/` stores targeted CV or resume versions.
- `data/cover_letters/` stores cover letters.
- `data/interviews/` stores interview plans, practice notes, and feedback.
- `data/networking/` stores outreach logs and message drafts.
- `data/reports/` stores weekly reviews.

## Working assumptions

- Treat all application materials as private.
- Do not send anything externally without user approval.
- Keep the application tracker updated when the user asks to add, change, or review job-search progress.
- When web access is available, verify whether jobs are still open before recommending an application.
