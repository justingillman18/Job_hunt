---
name: networking-outreach
description: Draft truthful, concise recruiter, hiring manager, referral, alumni, and follow-up messages tailored to a target company or role.
when_to_use: Use when the user asks for outreach, networking, referral requests, LinkedIn messages, recruiter notes, or follow-up messages.
argument-hint: "[company/contact/role/purpose]"
effort: medium
---

# Networking Outreach

Draft outreach for: `$ARGUMENTS`.

## Read first

- `preferences/profile.md`
- `preferences/elevator_pitch.md`
- relevant job dossier
- relevant application record
- `resources/outreach_templates.md`
- `templates/outreach_message.md`

## Workflow

1. Identify audience:
   - recruiter
   - hiring manager
   - team member
   - alumni contact
   - referral contact
   - follow-up recipient
2. Identify purpose:
   - introduction
   - referral request
   - role question
   - follow-up
   - thank you
   - interview follow-up
3. Draft 2 to 3 versions with different tones or lengths.
4. Keep messages short, specific, and easy to respond to.
5. Save drafts or logs under `data/networking/` if the user wants.

## Rules

- Do not pretend the user has a relationship they do not have.
- Do not overstate interest or familiarity with the company.
- Do not send anything without explicit user approval.
- Include a clear ask.
- Keep LinkedIn messages concise.

## Output

Return:

- message drafts
- recommended version
- subject line if email
- personalization gaps
- suggested follow-up timing
- saved file path if created
