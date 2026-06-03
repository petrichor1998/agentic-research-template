#!/usr/bin/env python3
"""Create a new paper folder from the template."""

from __future__ import annotations

import argparse
import re
import shutil
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "papers" / "_template"


def slug(value: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    if not cleaned:
        raise SystemExit("Paper id cannot be empty.")
    return cleaned


def replace_placeholders(path: Path, paper_id: str, title: str) -> None:
    text = path.read_text(encoding="utf-8")
    text = text.replace("id: TBD", f"id: {paper_id}")
    text = text.replace("id: TBD", f"id: {paper_id}")
    text = text.replace("title: TBD", f"title: {title}")
    text = text.replace("created: YYYY-MM-DD", f"created: {date.today().isoformat()}")
    text = text.replace("## Working Title\n\nTBD", f"## Working Title\n\n{title}")
    text = text.replace("YYYY-MM-DD", date.today().isoformat())
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paper_id")
    parser.add_argument("--title", default=None)
    args = parser.parse_args()

    paper_id = slug(args.paper_id)
    title = args.title or paper_id.replace("-", " ").title()
    target = ROOT / "papers" / paper_id
    if target.exists():
        raise SystemExit(f"Paper already exists: {target}")
    shutil.copytree(TEMPLATE, target)
    for path in target.glob("*"):
        if path.is_file():
            replace_placeholders(path, paper_id, title)
    print(f"Created paper: {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
