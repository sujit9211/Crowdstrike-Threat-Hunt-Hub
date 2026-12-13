#!/usr/bin/env python3
"""Generate topic indexes and the root hunt catalogue using only the stdlib."""
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
HUNT_ROOT = ROOT / "CrowdStrike"
SKIP_NAMES = {"README.md", "index.md"}

def front_matter(text):
    """Read a deliberately small subset of YAML front matter."""
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    data = {}
    current_list = None
    for raw in parts[1].strip().splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  - ") and current_list:
            data[current_list].append(line[4:].strip().strip("'\""))
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not match:
            continue
        key, value = match.groups()
        if value == "":
            data[key] = []
            current_list = key
        else:
            data[key] = value.strip().strip("'\"")
            current_list = None
    return data

def title_from(text, fallback):
    match = re.search(r"^#\s+(.+)$", text, re.M)
    return match.group(1).strip() if match else fallback.replace("-", " ").replace("_", " ").title()

def relative_link(source_dir, target):
    return Path(__import__("os").path.relpath(target, source_dir)).as_posix()

def collect_hunts(folder):
    items = []
    for path in sorted(folder.rglob("*.md")):
        if path.name.lower() in SKIP_NAMES or "README.md" == path.name:
            continue
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        text = path.read_text(encoding="utf-8")
        meta = front_matter(text)
        title = meta.get("title") or title_from(text, path.stem)
        items.append((path, title, meta))
    return items

def make_index(folder, items, check=False):
    rel_folder = folder.relative_to(ROOT).as_posix()
    lines = [f"# {folder.name.replace('-', ' ')}", "", "Hunting documents in this category. Add new hunts as Markdown files and rerun `python scripts/build_indexes.py`.", ""]
    if not items:
        lines += ["_No hunts have been added yet._", ""]
    else:
        lines += ["| Hunt | Platform | Query language | Status | MITRE |", "|---|---|---|---|---|"]
        for path, title, meta in items:
            link = relative_link(folder, path)
            mitre = meta.get("mitre", [])
            if isinstance(mitre, list):
                mitre = ", ".join(mitre)
            lines.append(f"| [{title}]({link}) | {meta.get('platform', 'Not specified')} | {meta.get('query_language', 'Not specified')} | {meta.get('status', 'draft')} | {mitre or '—'} |")
        lines.append("")
    target = folder / "README.md"
    content = "\n".join(lines)
    if check:
        return target.exists() and target.read_text(encoding="utf-8") == content
    target.write_text(content, encoding="utf-8")
    return True

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if generated indexes are out of date.")
    args = parser.parse_args()
    topic_folders = [p for p in HUNT_ROOT.iterdir() if p.is_dir()]
    all_items = []
    ok = True
    for folder in sorted(topic_folders):
        items = collect_hunts(folder)
        all_items.extend(items)
        ok = make_index(folder, items, args.check) and ok
    catalogue = ["# Hunting Catalogue", "", "Automatically generated from Markdown hunt files under `CrowdStrike/`.", "", "| Hunt | Category | Platform | Status |", "|---|---|---|---|"]
    for path, title, meta in all_items:
        rel = path.relative_to(ROOT).as_posix()
        category = path.parent.relative_to(HUNT_ROOT).as_posix()
        catalogue.append(f"| [{title}]({rel}) | {category} | {meta.get('platform', 'Not specified')} | {meta.get('status', 'draft')} |")
    catalogue.append("")
    target = ROOT / "CrowdStrike" / "README.md"
    content = "\n".join(catalogue)
    if args.check:
        ok = target.exists() and target.read_text(encoding="utf-8") == content and ok
    else:
        target.write_text(content, encoding="utf-8")
    if not ok:
        print("Generated indexes are out of date. Run: python scripts/build_indexes.py")
        return 1
    print("Indexes are up to date." if args.check else "Indexes generated.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
