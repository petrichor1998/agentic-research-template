#!/usr/bin/env python3
"""Print a concise handoff summary from project memory."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> str:
    file_path = ROOT / path
    if not file_path.exists():
        return "[missing]"
    return file_path.read_text(encoding="utf-8").strip()


def tail_heading_section(path: str, max_lines: int = 24) -> str:
    text = read(path)
    lines = text.splitlines()
    if len(lines) <= max_lines:
        return text
    return "\n".join(lines[-max_lines:])


def main() -> None:
    print("# Session Handoff")
    print("")
    print("## Current Focus")
    print(read("memory/current_focus.md"))
    print("")
    print("## Next Steps")
    print(read("memory/next_steps.md"))
    print("")
    print("## Todo")
    print(read("memory/todo.md"))
    print("")
    print("## Recent Journal Tail")
    print(tail_heading_section("memory/project_journal.md"))
    print("")
    print("## Consistency Check")
    print("Run: python3 scripts/check_repo_consistency.py")


if __name__ == "__main__":
    main()
