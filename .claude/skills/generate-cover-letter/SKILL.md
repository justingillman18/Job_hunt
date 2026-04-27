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
- relevant job dossier in `data/jobs/`
- **relevant company dossier in `data/company_research/`** - if missing, suggest `/research-company` first or build a minimal dossier inline; a generic cover letter without company specifics is a wasted application
- `resources/letter_styles.md`
- `templates/cover_letter.md`

## Workflow

1. Identify the employer's likely priorities from the job description AND from the company dossier (strategic priorities, recent signals).
2. Select 2 to 3 strongest evidence points from the user's master CV that map to those priorities.
3. **Anchor the "why this company" paragraph in one specific, verifiable fact** from the company dossier (a recent launch, strategic move, public statement, customer win). No generic enthusiasm.
4. Choose an appropriate tone and structure aligned with the company's culture signals.
5. Draft a concise cover letter or answer.
6. Save it in `data/cover_letters/`.
7. Provide a short rationale and any missing evidence questions.

## Rules

- Do not restate the CV line by line.
- Do not invent personal passion for an industry or company.
- Reject any draft whose "why this company" sentence could be reused for a competitor unchanged.
- Avoid generic claims that could apply to anyone.
- Keep the letter specific, direct, and employer-focused.
- Cite only company facts traceable to the dossier or the job description.
- If selection criteria are required, address each criterion explicitly.

## Output

Return:

- cover letter file path
- brief rationale
- evidence used
- possible improvements if the user can provide more facts
