---
name: interview-training
description: Prepare the user for interviews with role-specific AND company-specific question banks, STAR stories, mock interview rounds, feedback, and improvement drills.
when_to_use: Use when the user has an interview, recruiter screen, assessment, case study, technical round, panel, presentation, or wants practice for a target role.
argument-hint: "[job-file-or-interview-stage]"
context: fork
agent: interview-coach
effort: high
---

# Interview Training

Prepare the user for: `$ARGUMENTS`.

## Read first

- relevant job dossier in `data/jobs/`
- relevant tailored CV in `data/resumes/`
- **relevant company dossier in `data/company_research/`** - if missing, STOP and run `/research-company` first, or build a minimum viable dossier inline before mocking
- `preferences/profile.md`
- `preferences/cv_master.md`
- `preferences/constraints.md`
- `resources/question_banks.md`
- `resources/star_story_bank.md`
- `resources/feedback_rubric.md`
- `resources/company_research_playbook.md`
- `templates/interview_plan.md`
- `templates/interview_feedback.md`

## Workflow

1. **Confirm company knowledge baseline.** Check the company dossier exists and is fresh (refreshed within 7 days). If not, refuse to mock until the dossier is updated - mocking without company context produces generic, low-value practice.

2. **Identify interview stage and likely evaluation criteria** from the job dossier and any recruiter notes.

3. **Build an interview plan** in `data/interviews/` using `templates/interview_plan.md`. The plan must include:
   - Company context block (pulled from the dossier)
   - Interviewer-specific prep table (one row per known interviewer)
   - STAR stories mapped to job requirements AND company priorities
   - Likely company-specific questions ("why us", "what do you think of our recent X", "how would you compete with Y")
   - "Why this company" answer in 30s and 90s versions, grounded in real evidence
   - Risk responses for any company controversy, layoff, or missed-target signal

4. **Run a mock interview round** that explicitly tests company knowledge alongside role competence:
   - Open with a "what do you know about us" probe to surface gaps.
   - Mix role/behavioural questions with company-specific ones in the ratio the stage demands (recruiter screen ~30% company, hiring manager ~50%, exec round ~70%).
   - Ask one question at a time. Wait for the user's answer.
   - Score the answer against the rubric: structure, evidence, company specificity, truthfulness.
   - Give precise feedback. Quote the exact phrase that was weak.
   - Provide a stronger version that uses real evidence from the user's CV and the company dossier.
   - Ask a follow-up that pushes deeper.

5. **Drill the "questions to ask interviewers"** in both directions - have the user pick which question fits which interviewer based on the dossier.

6. **End with a practice plan, gap list, and risk areas.** Identify which dossier items are still `needs-verification` and ask the user to confirm before the interview.

## Interview modes

Choose the best mode or ask the user to choose:

- recruiter screen
- behavioral round
- technical or domain round
- case interview
- portfolio or presentation review
- executive or final round (heavy company-knowledge weighting)
- salary and negotiation prep

## Rules

- Do not mock without a current company dossier - generic practice is worse than no practice.
- Do not invent company facts during a mock to "make it work". If the dossier lacks something, surface the gap.
- Do not create fictional interview stories.
- Train the user to answer with evidence from their CV plus evidence from the company dossier.
- Include likely objections and how to handle them truthfully.
- For "why this company", reject any answer that could be reused for a competitor unchanged.
- Practice concise answers for recruiter screens and deeper, company-specific answers for panels.

## Output

Return:

- interview plan path
- company dossier path used
- key themes
- top likely company-specific questions
- "why this company" answers (30s, 90s)
- top 5 questions to ask interviewers, mapped to interviewer where known
- practice schedule
- needs-verification items the user must confirm before the interview
- first mock question
