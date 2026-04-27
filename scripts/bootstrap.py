#!/usr/bin/env python3
"""Bootstrap editable private files from templates."""
from __future__ import annotations

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]

COPIES = [
    ("preferences/job_preferences.template.yaml", "preferences/job_preferences.yaml"),
    ("preferences/profile.template.md", "preferences/profile.md"),
    ("preferences/cv_master.template.md", "preferences/cv_master.md"),
    ("preferences/constraints.template.md", "preferences/constraints.md"),
    ("preferences/elevator_pitch.template.md", "preferences/elevator_pitch.md"),
    ("data/application_tracker.template.csv", "data/application_tracker.csv"),
]

DIRS = [
    "data/applications",
    "data/jobs",
    "data/interviews",
    "data/networking",
    "data/resumes",
    "data/cover_letters",
    "data/company_research",
    "data/reports",
]


def main() -> None:
    created = []
    skipped = []
    for directory in DIRS:
        path = ROOT / directory
        path.mkdir(parents=True, exist_ok=True)
        keep = path / ".gitkeep"
        keep.touch(exist_ok=True)

    for source, destination in COPIES:
        src = ROOT / source
        dst = ROOT / destination
        if dst.exists():
            skipped.append(str(dst.relative_to(ROOT)))
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        created.append(str(dst.relative_to(ROOT)))

    print("Bootstrap complete.")
    if created:
        print("Created:")
        for item in created:
            print(f"  - {item}")
    if skipped:
        print("Skipped existing files:")
        for item in skipped:
            print(f"  - {item}")


if __name__ == "__main__":
    main()
