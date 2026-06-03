#!/usr/bin/env python3
"""Install repo-owned Codex skills in a cross-platform way."""

from __future__ import annotations

import os
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "codex_skills"


def codex_home() -> Path:
    configured = os.environ.get("CODEX_HOME")
    if configured:
        return Path(configured).expanduser()
    return Path.home() / ".codex"


def main() -> None:
    target_root = codex_home() / "skills"
    target_root.mkdir(parents=True, exist_ok=True)

    for skill_dir in sorted(SOURCE.iterdir()):
        if not skill_dir.is_dir():
            continue
        target = target_root / skill_dir.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(skill_dir, target)
        print(f"installed {skill_dir.name} -> {target}")


if __name__ == "__main__":
    main()
