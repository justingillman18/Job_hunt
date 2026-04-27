---
name: ingest-job-description
description: Convert a pasted job description, job URL, or existing job file into a structured job dossier with requirements, keywords, risks, and application strategy.
when_to_use: Use when the user pastes a job description, provides a job link, or asks whether a specific role is worth applying to.
argument-hint: "[job-url-or-file-or-pasted-description]"
effort: high
---

# Ingest Job Description

Use this skill to turn `$ARGUMENTS` into a structured job dossier.

## Inputs

The user may provide:

- A pasted job description.
- A URL.
- A file path under `data/jobs/`.
- A partial role description from a recruiter.

Read supporting resources:

- `resources/job_extraction_schema.md`
- `resources/red_flags.md`
- `templates/job_record.md`

## Workflow

1. Capture source information:
   - company
   - role title
   - source URL if available
   - source type
   - date checked
2. Extract requirements:
   - must-have skills
   - nice-to-have skills
   - responsibilities
   - seniority signals
   - tools and technologies
   - domain knowledge
   - leadership expectations
   - location, work model, and travel
   - compensation and benefits if available
3. Identify keywords and phrases worth mirroring truthfully in application materials.
4. Identify red flags, ambiguities, and missing information.
5. Map likely interview themes.
6. Save or update a job dossier in `data/jobs/` using `templates/job_record.md`.
7. Recommend next step. **For any role the user is seriously considering, the default next step is `/research-company {{company}}`** before tailoring CV, drafting cover letter, or doing outreach. Other options:
   - `/research-company` (default for serious applications)
   - `/tailor-cv` (only after company dossier exists)
   - `/generate-cover-letter` (only after company dossier exists)
   - `/networking-outreach`
   - ask recruiter questions
   - skip

## Output

Return:

- concise role summary
- requirement map
- keyword list
- risks and red flags
- fit hypothesis
- recommended next action
- saved file path
