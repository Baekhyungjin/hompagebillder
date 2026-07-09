#!/usr/bin/env python3
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_SKILLS = [
    "codex-homepage-skill",
    "claude-code-homepage-skill",
    "antigrapty-homepage-skill",
]

REQUIRED_FILES = [
    "README.md",
    "SKILL.md",
    "START_PROMPT.md",
    "DEFAULTS.md",
    "VALIDATION_HARNESS.md",
    "skill.json",
    "examples/input_homepage_brief.md",
    "checklists/final_verification.md",
]

REQUIRED_PHRASES = [
    "추가 질문",
    "기본값",
    "검증",
    "최대 3회",
    "확장",
]

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)

def main() -> None:
    for skill in REQUIRED_SKILLS:
        base = ROOT / "skills" / skill
        if not base.exists():
            fail(f"missing skill directory: {base}")

        for rel in REQUIRED_FILES:
            path = base / rel
            if not path.exists():
                fail(f"missing required file: {path}")

        meta_path = base / "skill.json"
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(f"invalid skill.json in {skill}: {exc}")

        for key in ["name", "version", "target", "description"]:
            if key not in meta or not meta[key]:
                fail(f"skill.json missing key {key} in {skill}")

        skill_text = (base / "SKILL.md").read_text(encoding="utf-8")
        for phrase in REQUIRED_PHRASES:
            if phrase not in skill_text:
                fail(f"SKILL.md in {skill} missing phrase: {phrase}")

    print("OK: repository structure is valid")

if __name__ == "__main__":
    main()
