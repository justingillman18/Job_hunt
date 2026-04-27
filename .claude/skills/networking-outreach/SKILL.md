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
- relevant job dossier in `data/jobs/`
- **relevant company dossier in `data/company_research/`** - if missing, suggest `/research-company` first; for warm outreach to a known person, light research is acceptable
- relevant application record in `data/applications/`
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
3. **Pull personalization signals from the company dossier:** recent product launch, public talk by the recipient, shared alumni, recent funding, a strategic move, or a customer announcement. Each draft should reference one specific, verifiable hook - not generic admiration.
4. **For named individuals**, use any background notes from the company dossier's hiring team table. If the recipient is not in the dossier, do a light LinkedIn check and add findings back to the dossier.
5. Draft 2 to 3 versions with different tones or lengths.
6. Keep messages short, specific, and easy to respond to.
7. Save drafts or logs under `data/networking/` if the user wants.

## Rules

- Do not pretend the user has a relationship they do not have.
- Do not overstate interest or familiarity with the company.
- Do not invent personalization. Every reference to the company or recipient must be traceable to the dossier or a verified source.
- Reject any draft whose body could be reused unchanged for a competitor.
- Do not send anything without explicit user approval.
- Include a clear ask.
- Keep LinkedIn messages concise.

## Output

Return:

- message drafts
- recommended version
- subject line if email
- specific personalization hook used (with source)
- personalization gaps and `needs-verification` items
- suggested follow-up timing
- saved file path if created
