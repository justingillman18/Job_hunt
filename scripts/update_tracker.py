#!/usr/bin/env python3
"""Simple CSV application tracker helper for Job Hunt Claude Kit."""
from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path
import re
import sys
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[4] if ".claude" in Path(__file__).parts else Path(__file__).resolve().parents[1]
TRACKER = ROOT / "data" / "application_tracker.csv"
TEMPLATE = ROOT / "data" / "application_tracker.template.csv"
APPLICATIONS = ROOT / "data" / "applications"

FIELDS = [
    "application_id",
    "job_id",
    "company",
    "role_title",
    "location",
    "work_model",
    "source_url",
    "status",
    "priority",
    "date_found",
    "date_applied",
    "next_action",
    "next_action_due",
    "follow_up_due",
    "contact_name",
    "contact_email",
    "salary_range",
    "notes",
    "last_updated",
]


def slug(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "unknown"


def today() -> str:
    return date.today().isoformat()


def ensure_tracker() -> None:
    TRACKER.parent.mkdir(parents=True, exist_ok=True)
    if TRACKER.exists():
        return
    if TEMPLATE.exists():
        TRACKER.write_text(TEMPLATE.read_text(encoding="utf-8"), encoding="utf-8")
    else:
        with TRACKER.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


def read_rows() -> List[Dict[str, str]]:
    ensure_tracker()
    with TRACKER.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    for row in rows:
        for field in FIELDS:
            row.setdefault(field, "")
    return rows


def write_rows(rows: List[Dict[str, str]]) -> None:
    ensure_tracker()
    with TRACKER.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in FIELDS})


def find_row(rows: List[Dict[str, str]], company: str, role: str) -> Dict[str, str] | None:
    company_s = slug(company)
    role_s = slug(role)
    for row in rows:
        if slug(row.get("company", "")) == company_s and slug(row.get("role_title", "")) == role_s:
            return row
    return None


def create_application_record(row: Dict[str, str]) -> Path:
    APPLICATIONS.mkdir(parents=True, exist_ok=True)
    app_id = row["application_id"]
    path = APPLICATIONS / f"{app_id}.md"
    if path.exists():
        return path
    content = f"""# {row['company']} - {row['role_title']}

## Metadata

- Application ID: {row['application_id']}
- Job ID: {row.get('job_id', '')}
- Company: {row['company']}
- Role: {row['role_title']}
- Status: {row['status']}
- Priority: {row.get('priority', '')}
- Source URL: {row.get('source_url', '')}
- Date found: {row.get('date_found', '')}
- Date applied: {row.get('date_applied', '')}
- Last updated: {row.get('last_updated', '')}

## Current next action

{row.get('next_action', '')}

## Notes

{row.get('notes', '')}

## Timeline

- {row.get('last_updated', today())}: Record created.
"""
    path.write_text(content, encoding="utf-8")
    return path


def cmd_init(args: argparse.Namespace) -> None:
    ensure_tracker()
    print(f"Tracker ready: {TRACKER}")


def cmd_add(args: argparse.Namespace) -> None:
    rows = read_rows()
    existing = find_row(rows, args.company, args.role)
    if existing:
        print("Existing row found. Use update to change it.")
        print(existing)
        return
    app_id = f"{today()}-{slug(args.company)}-{slug(args.role)}"
    row = {field: "" for field in FIELDS}
    row.update({
        "application_id": app_id,
        "job_id": args.job_id or app_id,
        "company": args.company,
        "role_title": args.role,
        "location": args.location or "",
        "work_model": args.work_model or "",
        "source_url": args.source_url or "",
        "status": args.status,
        "priority": args.priority or "",
        "date_found": args.date_found or today(),
        "date_applied": args.date_applied or "",
        "next_action": args.next_action or "Evaluate fit and decide whether to apply.",
        "next_action_due": args.next_action_due or "",
        "notes": args.notes or "",
        "last_updated": today(),
    })
    rows.append(row)
    write_rows(rows)
    record_path = create_application_record(row)
    print(f"Added: {args.company} - {args.role}")
    print(f"Tracker: {TRACKER}")
    print(f"Application record: {record_path}")


def cmd_update(args: argparse.Namespace) -> None:
    rows = read_rows()
    row = find_row(rows, args.company, args.role)
    if not row:
        print("No matching row found. Use add first.", file=sys.stderr)
        sys.exit(1)
    if args.status:
        row["status"] = args.status
    if args.next_action is not None:
        row["next_action"] = args.next_action
    if args.next_action_due is not None:
        row["next_action_due"] = args.next_action_due
    if args.date_applied is not None:
        row["date_applied"] = args.date_applied
    if args.notes:
        existing = row.get("notes", "")
        row["notes"] = (existing + " | " if existing else "") + args.notes
    row["last_updated"] = today()
    write_rows(rows)
    create_application_record(row)
    print(f"Updated: {args.company} - {args.role}")
    print(f"Tracker: {TRACKER}")


def cmd_list(args: argparse.Namespace) -> None:
    rows = read_rows()
    if args.status:
        rows = [r for r in rows if r.get("status") == args.status]
    for row in rows:
        print(f"{row.get('status',''):18} {row.get('company','')} - {row.get('role_title','')} | next: {row.get('next_action','')}")


def cmd_summary(args: argparse.Namespace) -> None:
    rows = read_rows()
    counts: Dict[str, int] = {}
    for row in rows:
        status = row.get("status") or "unknown"
        counts[status] = counts.get(status, 0) + 1
    print(f"Tracker: {TRACKER}")
    print(f"Total roles: {len(rows)}")
    for status, count in sorted(counts.items()):
        print(f"{status}: {count}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Job Hunt Claude Kit tracker helper")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init")
    init.set_defaults(func=cmd_init)

    add = sub.add_parser("add")
    add.add_argument("company")
    add.add_argument("role")
    add.add_argument("--status", default="identified")
    add.add_argument("--priority", default="")
    add.add_argument("--job-id", default="")
    add.add_argument("--location", default="")
    add.add_argument("--work-model", default="")
    add.add_argument("--source-url", default="")
    add.add_argument("--date-found", default="")
    add.add_argument("--date-applied", default="")
    add.add_argument("--next-action", default="")
    add.add_argument("--next-action-due", default="")
    add.add_argument("--notes", default="")
    add.set_defaults(func=cmd_add)

    update = sub.add_parser("update")
    update.add_argument("company")
    update.add_argument("role")
    update.add_argument("--status", default="")
    update.add_argument("--next-action", default=None)
    update.add_argument("--next-action-due", default=None)
    update.add_argument("--date-applied", default=None)
    update.add_argument("--notes", default="")
    update.set_defaults(func=cmd_update)

    list_cmd = sub.add_parser("list")
    list_cmd.add_argument("--status", default="")
    list_cmd.set_defaults(func=cmd_list)

    summary = sub.add_parser("summary")
    summary.set_defaults(func=cmd_summary)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
