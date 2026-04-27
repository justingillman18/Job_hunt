# Getting Started

## Step 1: Bootstrap private files

Run:

```bash
python3 scripts/bootstrap.py
```

This copies template files into editable live files and creates the tracker CSV if missing.

## Step 2: Fill core preferences

Edit:

- `SYSTEM_PROMPT.md`
- `preferences/job_preferences.yaml`
- `preferences/profile.md`
- `preferences/cv_master.md`
- `preferences/constraints.md`
- `preferences/elevator_pitch.md`

## Step 3: Start Claude Code

Use:

```bash
claude
```

Or:

```bash
./scripts/launch_with_system_prompt.sh
```

## Step 4: Run skills

Start with:

```text
/setup-profile
/research-jobs "your target role, domain, location"
```

Then use:

```text
/ingest-job-description
/tailor-cv
/generate-cover-letter
/application-tracker
/interview-training
/weekly-job-search-review
```
