#!/usr/bin/env python3
"""Create a new research thread from the template."""

from __future__ import annotations

import argparse
import re
import shutil
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "threads" / "_template"


def slug(value: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    if not cleaned:
        raise SystemExit("Thread id cannot be empty.")
    return cleaned


def replace_placeholders(path: Path, thread_id: str, title: str) -> None:
    text = path.read_text(encoding="utf-8")
    text = text.replace("id: TBD", f"id: {thread_id}")
    text = text.replace("title: TBD", f"title: {title}")
    text = text.replace("created: YYYY-MM-DD", f"created: {date.today().isoformat()}")
    text = text.replace("YYYY-MM-DD", date.today().isoformat())
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("thread_id")
    parser.add_argument("--title", default=None)
    args = parser.parse_args()

    thread_id = slug(args.thread_id)
    title = args.title or thread_id.replace("-", " ").title()
    target = ROOT / "threads" / thread_id
    if target.exists():
        raise SystemExit(f"Thread already exists: {target}")
    shutil.copytree(TEMPLATE, target)
    for path in target.glob("*"):
        if path.is_file():
            replace_placeholders(path, thread_id, title)
    print(f"Created thread: {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
