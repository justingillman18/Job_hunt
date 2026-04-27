---
name: weekly-job-search-review
description: Review the user's job-search pipeline, application statuses, interview readiness, follow-up needs, and next-week plan.
argument-hint: "[optional date range or focus]"
disable-model-invocation: true
context: fork
agent: application-ops
effort: high
---

# Weekly Job Search Review

Review the job-search pipeline for: `$ARGUMENTS`.

## Read first

- `data/application_tracker.csv`
- `data/jobs/`
- `data/applications/`
- `data/interviews/`
- `data/networking/`
- `preferences/job_preferences.yaml`
- `resources/report_checklist.md`
- `templates/weekly_review.md`

## Workflow

1. Summarize pipeline counts by status.
2. Identify active roles with no next action.
3. Identify stale applications and follow-ups due.
4. Identify upcoming interviews and prep gaps.
5. Evaluate job-search quality:
   - fit scores
   - source quality
   - application volume
   - referral or networking coverage
   - conversion rates if enough data exists
6. Create a weekly report in `data/reports/`.
7. Recommend next week's plan.

## Output

Return:

- weekly report path
- pipeline summary
- biggest bottleneck
- top 5 next actions
- roles to prioritize
- roles to drop or deprioritize
- interview prep actions
- networking actions
