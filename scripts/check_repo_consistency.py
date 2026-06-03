#!/usr/bin/env python3
"""Lightweight consistency check for the research scaffold."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "AGENTS.md",
    "README.md",
    "research_manifest.yaml",
    "memory/project_brief.md",
    "memory/current_focus.md",
    "memory/next_steps.md",
    "memory/todo.md",
    "memory/decision_log.md",
    "ideas/inbox.md",
    "threads/_template/overview.md",
    "papers/_template/evidence.yaml",
    "docs/workflow.md",
    "docs/repo_lifecycle.md",
    "docs/agent_protocol.md",
    "scripts/context_pack.py",
    "scripts/prepare_handoff.py",
    "codex_skills/research-session/SKILL.md",
    "codex_skills/idea-to-experiment/SKILL.md",
    "codex_skills/paper-evidence/SKILL.md",
    "codex_skills/repo-consistency/SKILL.md",
]

EXPECTED_TEXT = {
    "AGENTS.md": ["research_manifest.yaml", "prepare_handoff.py", "memory/decision_log.md"],
    "README.md": ["research_manifest.yaml", "context_pack.py", "codex_skills"],
    "docs/repo_lifecycle.md": ["separate repo", "lineage.md", "new_thread.py"],
    "docs/agent_protocol.md": ["Context Budget", "Handoff Standard", "Skill Use"],
}


def main() -> None:
    errors = []
    warnings = []

    for rel in REQUIRED_PATHS:
        if not (ROOT / rel).exists():
            errors.append(f"missing required path: {rel}")

    for rel, needles in EXPECTED_TEXT.items():
        path = ROOT / rel
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for needle in needles:
            if needle not in text:
                warnings.append(f"{rel} does not mention `{needle}`")

    print("Research scaffold consistency check")
    print(f"root: {ROOT}")
    print("")

    if errors:
        print("ERROR")
        for item in errors:
            print(f"- {item}")
    else:
        print("OK")
        print("- required paths exist")

    if warnings:
        print("")
        print("WARN")
        for item in warnings:
            print(f"- {item}")

    if errors:
        raise SystemExit(1)

    print("")
    print("Result: clean" if not warnings else "Result: warnings")


if __name__ == "__main__":
    main()
