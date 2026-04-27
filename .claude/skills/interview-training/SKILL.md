---
name: interview-training
description: Prepare the user for interviews with role-specific question banks, STAR stories, mock interview rounds, feedback, and improvement drills.
when_to_use: Use when the user has an interview, recruiter screen, assessment, case study, technical round, panel, presentation, or wants practice for a target role.
argument-hint: "[job-file-or-interview-stage]"
context: fork
agent: interview-coach
effort: high
---

# Interview Training

Prepare the user for: `$ARGUMENTS`.

## Read first

- relevant job dossier
- relevant tailored CV
- `preferences/profile.md`
- `preferences/cv_master.md`
- company research if available
- `resources/question_banks.md`
- `resources/star_story_bank.md`
- `resources/feedback_rubric.md`
- `templates/interview_plan.md`
- `templates/interview_feedback.md`

## Workflow

1. Identify interview stage and likely evaluation criteria.
2. Build an interview plan in `data/interviews/`.
3. Map job requirements to likely questions.
4. Build a STAR story bank from real user evidence.
5. Run a mock interview round:
   - ask one question at a time
   - wait for the user's answer
   - score the answer
   - give precise feedback
   - provide a stronger version
   - ask a follow-up question
6. End with a practice plan and risk areas.

## Interview modes

Choose the best mode or ask the user to choose:

- recruiter screen
- behavioral round
- technical or domain round
- case interview
- portfolio or presentation review
- executive or final round
- salary and negotiation prep

## Rules

- Do not create fictional interview stories.
- Train the user to answer with evidence, not vague claims.
- Include likely objections and how to handle them truthfully.
- Practice concise answers for recruiter screens and deeper answers for panels.

## Output

Return:

- interview plan path
- key themes
- top likely questions
- practice schedule
- first mock question
