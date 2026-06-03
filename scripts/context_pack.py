#!/usr/bin/env python3
"""Suggest a small task-oriented context pack for an agent session."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

ALWAYS = [
    "AGENTS.md",
    "research_manifest.yaml",
    "memory/project_brief.md",
    "memory/current_focus.md",
    "memory/next_steps.md",
    "memory/todo.md",
]

IGNORE_PARTS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".venv",
    "venv",
    "data",
    "datasets",
    "artifacts",
    "outputs",
    "logs",
}

PATH_BONUS = {
    "memory/": 5,
    "docs/": 4,
    "threads/": 6,
    "papers/": 6,
    "configs/": 4,
    "scripts/": 3,
    "codex_skills/": 2,
}


def tokenize(text: str) -> list[str]:
    return [token for token in re.split(r"[^a-zA-Z0-9_]+", text.lower()) if len(token) > 1]


def should_ignore(path: Path) -> bool:
    return any(part in IGNORE_PARTS for part in path.parts)


def gather_files() -> list[Path]:
    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or should_ignore(path.relative_to(ROOT)):
            continue
        if path.suffix.lower() in {".pyc", ".png", ".jpg", ".jpeg", ".pdf", ".pt", ".pth"}:
            continue
        files.append(path)
    return files


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def score(path: Path, tokens: list[str]) -> int:
    rel = str(path.relative_to(ROOT))
    lowered_rel = rel.lower()
    text = read_text(path).lower()
    value = 0
    for prefix, bonus in PATH_BONUS.items():
        if rel.startswith(prefix):
            value += bonus
    for token in tokens:
        if token in lowered_rel:
            value += 5
        value += min(text.count(token), 6)
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", required=True)
    parser.add_argument("--max-files", type=int, default=12)
    parser.add_argument("--include-content", action="store_true")
    parser.add_argument("--preview-lines", type=int, default=20)
    args = parser.parse_args()

    tokens = tokenize(args.task)
    selected = [rel for rel in ALWAYS if (ROOT / rel).exists()]
    candidates = []
    for path in gather_files():
        rel = str(path.relative_to(ROOT))
        if rel in selected:
            continue
        path_score = score(path, tokens)
        if path_score > 0:
            candidates.append((path_score, rel))

    candidates.sort(key=lambda item: (-item[0], item[1]))
    selected.extend(rel for _, rel in candidates[: max(args.max_files - len(selected), 0)])

    print(f"Task: {args.task}")
    print("")
    print("Suggested context pack:")
    for index, rel in enumerate(selected, 1):
        print(f"{index}. {rel}")
        if args.include_content:
            preview = "\n".join(read_text(ROOT / rel).splitlines()[: args.preview_lines])
            print("")
            print(preview)
            print("")


if __name__ == "__main__":
    main()
