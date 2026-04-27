---
name: generate-cover-letter
description: Create a concise, truthful, targeted cover letter or application response using the job dossier and master CV evidence.
when_to_use: Use when a job application asks for a cover letter, motivation statement, selection criteria, or short application answer.
argument-hint: "[job-file-or-description] [style optional]"
effort: medium
---

# Generate Cover Letter

Create a targeted cover letter for: `$ARGUMENTS`.

## Read first

- `preferences/cv_master.md`
- `preferences/profile.md`
- `preferences/elevator_pitch.md`
- relevant job dossier
- `resources/letter_styles.md`
- `templates/cover_letter.md`

## Workflow

1. Identify the employer's likely priorities from the job description.
2. Select 2 to 3 strongest evidence points from the user's master CV.
3. Choose an appropriate tone and structure.
4. Draft a concise cover letter or answer.
5. Save it in `data/cover_letters/`.
6. Provide a short rationale and any missing evidence questions.

## Rules

- Do not restate the CV line by line.
- Do not invent personal passion for an industry or company.
- Avoid generic claims that could apply to anyone.
- Keep the letter specific, direct, and employer-focused.
- If selection criteria are required, address each criterion explicitly.

## Output

Return:

- cover letter file path
- brief rationale
- evidence used
- possible improvements if the user can provide more facts
