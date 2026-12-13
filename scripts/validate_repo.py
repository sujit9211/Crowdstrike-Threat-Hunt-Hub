#!/usr/bin/env python3
"""Lightweight repository checks; no third-party packages required."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_STATUS = {"draft", "reviewed", "tested", "deprecated"}
REQUIRED = {"title", "platform", "query_language", "category", "status"}

def parse_front_matter(text):
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    result = {}
    for line in parts[1].splitlines():
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line.strip())
        if match:
            result[match.group(1)] = match.group(2).strip().strip("'\"")
    return result

def main():
    errors = []
    hunt_files = [p for p in (ROOT / "CrowdStrike").rglob("*.md")
                  if p.name not in {"README.md"}]
    for path in hunt_files:
        text = path.read_text(encoding="utf-8")
        meta = parse_front_matter(text)
        rel = path.relative_to(ROOT)
        if not meta:
            errors.append(f"{rel}: missing YAML front matter")
            continue
        missing = sorted(REQUIRED - set(meta))
        if missing:
            errors.append(f"{rel}: missing metadata fields: {', '.join(missing)}")
        if meta.get("status") and meta["status"] not in ALLOWED_STATUS:
            errors.append(f"{rel}: invalid status '{meta['status']}'")
        if "```" not in text:
            errors.append(f"{rel}: no fenced code block found (add the query block)")
        if meta.get("status") == "tested" and "Not tested" in text:
            errors.append(f"{rel}: status is tested but validation still says Not tested")
    # Check local Markdown links, excluding URL links and anchors.
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
            target = target.split("#", 1)[0].strip()
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            candidate = (path.parent / target).resolve()
            if not candidate.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken local link: {target}")
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1
    print(f"Validation passed. Checked {len(hunt_files)} hunt document(s).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
