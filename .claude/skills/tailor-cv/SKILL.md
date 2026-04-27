---
name: tailor-cv
description: Tailor the user's CV or resume to a specific job description using only verified evidence from the master CV and user-provided facts.
when_to_use: Use when the user asks to customize, adapt, rewrite, improve, or optimize a CV or resume for a job.
argument-hint: "[job-file-or-description]"
context: fork
agent: cv-tailor
effort: high
---

# Tailor CV

Tailor the user's CV for: `$ARGUMENTS`.

## Read first

- `preferences/cv_master.md`
- `preferences/profile.md`
- `preferences/job_preferences.yaml`
- relevant job dossier or pasted job description
- `resources/ats_checklist.md`
- `resources/cv_tailoring_rules.md`
- `resources/accomplishment_bank_prompt.md`
- `templates/cv_tailoring_brief.md`

## Workflow

1. Extract the job's must-have requirements, nice-to-haves, keywords, and seniority signals.
2. Build a requirement-to-evidence map.
3. Identify strong evidence, weak evidence, and missing evidence.
4. Decide positioning:
   - target headline
   - summary angle
   - most relevant achievements
   - skills ordering
   - project or experience emphasis
5. Create a targeted CV version in `data/resumes/`.
6. Create a tailoring brief explaining:
   - what changed
   - why it changed
   - keywords added
   - evidence gaps
   - application risks
7. Suggest user-specific questions to fill gaps.

## Truth rules

- Do not add achievements, tools, dates, credentials, or metrics not supported by evidence.
- If a metric would help but is absent, add a placeholder only in a clearly marked question section, not in the CV.
- Do not over-optimize for ATS at the expense of human readability.
- Keep the CV appropriate for the user's market and industry.

## Output

Return:

- targeted CV file path
- tailoring brief file path
- top changes
- keyword coverage
- missing evidence
- recommended next step
