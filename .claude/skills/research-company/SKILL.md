---
name: research-company
description: Build a deep company dossier focused on interview preparation - business model, products, leadership, recent signals, culture, interview process intel, and tailored talking points.
when_to_use: Use when the user has an interview, recruiter screen, or active application and needs company-specific knowledge. Run this BEFORE interview-training. Also use when the user says "research [company]", "I have an interview at X", "what do I need to know about Y", or "prep me on this employer".
argument-hint: "[company-name] [role-title-optional] [stage-optional]"
context: fork
agent: company-researcher
effort: high
---

# Research Company

Build a company dossier for: `$ARGUMENTS`.

The output is the foundation for interview answers, "why us" reasoning, "questions to ask", networking personalization, and risk flags. Treat it as the canonical employer record.

## Read first

- relevant job dossier under `data/jobs/`
- relevant application record under `data/applications/`
- `preferences/profile.md`
- `preferences/job_preferences.yaml`
- `preferences/constraints.md`
- existing `data/company_research/{company}.md` if present (update, do not duplicate)
- `resources/company_research_playbook.md`
- `templates/company_research.md`

## Workflow

1. **Identify the entity precisely.** Confirm legal name, parent company, business unit, region, and the specific office or team if known. Many employers have similarly named subsidiaries.

2. **Source from authoritative places first** (in priority order):
   - Official site, careers page, product pages, "About / Leadership / Investors" sections
   - SEC filings, annual reports, investor decks if public
   - Recent press releases and earnings transcripts
   - Reputable journalism (FT, Reuters, Bloomberg, trade press)
   - LinkedIn for leadership and team structure
   - Glassdoor / Blind / Levels.fyi for interview process and compensation signals
   - Crunchbase / Pitchbook for funding history if private
   - Product reviews (G2, Trustpilot, app stores) for customer sentiment

3. **Extract and verify the dossier** using `templates/company_research.md`. Mark each claim as `confirmed`, `inferred`, or `needs-verification`. Always record source URL and date checked.

4. **Cover these dimensions:**
   - Business model and revenue sources
   - Products / services and recent launches
   - Customers, market segments, geographic footprint
   - Competitors and positioning
   - Recent signals (last 12 months): funding, earnings, layoffs, leadership changes, M&A, product launches, lawsuits, regulatory actions
   - Strategy and stated priorities
   - Culture signals: values, public DEI posture, employee reviews, leadership style
   - Hiring team and likely interviewers (LinkedIn lookup if possible)
   - Interview process intel from public sources
   - Financial health if available
   - Risks, controversies, and red flags

5. **Translate findings into interview assets:**
   - 3-5 talking points the user can use to demonstrate company knowledge
   - 5-8 thoughtful questions to ask interviewers (mix of role, team, strategy, culture)
   - "Why this company" angles grounded in real evidence
   - Likely company-specific behavioral questions ("how would you handle X given our recent Y")
   - Likely competitor/market questions
   - Risk areas the user should be ready to address (recent layoffs, controversy, missed earnings, etc.)

6. **Save the dossier** at `data/company_research/{company-slug}.md`. If a file exists, update it and append a "Last refreshed" entry rather than overwriting context.

7. **Cross-link** to relevant job dossiers and application records by mentioning the path in the dossier metadata.

## Rules

- Do not fabricate financials, leadership names, customer logos, or interview questions. Mark unknowns as `needs-verification`.
- Do not pull from login-only or paywalled content unless the user provides access.
- Distinguish company marketing language from independent reporting.
- Flag anything that conflicts with the user's `constraints.md` (e.g. industry exclusions, location, work model).
- Do not include private user data in the dossier.

## Output

Return:

- saved dossier path
- 5-bullet executive summary
- top 3 interview talking points
- top 5 questions to ask
- top 3 risks or things to clarify
- recommended next step (e.g. `/interview-training`, `/networking-outreach`, schedule informational chat)
- list of `needs-verification` items the user can confirm
