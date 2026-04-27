#!/usr/bin/env python3
"""Validate Job Hunt Claude Kit structure and skill metadata."""
from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "README.md",
    "SYSTEM_PROMPT.md",
    "CLAUDE.md",
    ".claude/CLAUDE.md",
    ".claude/settings.json",
    ".claude/skills",
    ".claude/agents",
    ".claude/rules",
    "preferences/job_preferences.template.yaml",
    "preferences/profile.template.md",
    "preferences/cv_master.template.md",
    "data/application_tracker.template.csv",
    "templates/job_record.md",
    "scripts/bootstrap.py",
]

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def main() -> None:
    errors: list[str] = []

    for rel in REQUIRED_PATHS:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required path: {rel}")

    skills_dir = ROOT / ".claude" / "skills"
    if skills_dir.exists():
        for skill in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            skill_md = skill / "SKILL.md"
            if not skill_md.exists():
                errors.append(f"Missing SKILL.md: {skill.relative_to(ROOT)}")
                continue
            text = skill_md.read_text(encoding="utf-8")
            frontmatter = parse_frontmatter(text)
            if not frontmatter.get("description"):
                errors.append(f"Skill missing description: {skill.relative_to(ROOT)}")
            name = frontmatter.get("name", skill.name)
            if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
                errors.append(f"Invalid skill name '{name}' in {skill.relative_to(ROOT)}")
            line_count = len(text.splitlines())
            if line_count > 500:
                errors.append(f"SKILL.md over 500 lines: {skill.relative_to(ROOT)} has {line_count}")

    agents_dir = ROOT / ".claude" / "agents"
    if agents_dir.exists():
        for agent in sorted(agents_dir.glob("*.md")):
            text = agent.read_text(encoding="utf-8")
            frontmatter = parse_frontmatter(text)
            if not frontmatter.get("name") or not frontmatter.get("description"):
                errors.append(f"Agent missing name or description: {agent.relative_to(ROOT)}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)

    print("Validation passed.")


if __name__ == "__main__":
    main()
