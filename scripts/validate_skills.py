#!/usr/bin/env python3
"""Validate all skills under skills/ against strict repository rules."""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024
MAX_SKILL_LINES = 500


def parse_frontmatter(content: str) -> tuple[dict[str, str], str] | None:
    """Extract simple key-value YAML frontmatter and body from a SKILL.md file."""
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return None

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break

    if end_idx is None:
        return None

    meta: dict[str, str] = {}
    current_key: str | None = None
    for line in lines[1:end_idx]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" in line and not line[0].isspace():
            key, _, val = line.partition(":")
            key = key.strip()
            val = val.strip().strip("'\"")
            meta[key] = val
            current_key = key
        elif current_key and line[0].isspace():
            continuation = line.strip()
            if meta[current_key]:
                meta[current_key] = f"{meta[current_key]} {continuation}"
            else:
                meta[current_key] = continuation

    body = "\n".join(lines[end_idx + 1 :]).strip()
    return meta, body


def validate_skill_dir(skill_dir: Path, check_dir_name: bool = True) -> list[str]:
    """Return a list of validation error messages for a skill directory."""
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.is_file():
        return [f"{skill_dir}: missing SKILL.md"]

    content = skill_md.read_text(encoding="utf-8")
    line_count = len(content.splitlines())
    if line_count > MAX_SKILL_LINES:
        errors.append(
            f"{skill_md}: exceeds {MAX_SKILL_LINES} lines ({line_count} lines); move details to references/"
        )

    parsed = parse_frontmatter(content)
    if parsed is None:
        return [f"{skill_md}: missing or unclosed YAML frontmatter (---)"]

    meta, body = parsed
    name = meta.get("name", "").strip()
    description = meta.get("description", "").strip()

    if not name:
        errors.append(f"{skill_md}: frontmatter missing required 'name' field")
    else:
        if len(name) > MAX_NAME_LENGTH:
            errors.append(f"{skill_md}: 'name' exceeds {MAX_NAME_LENGTH} characters")
        if not NAME_PATTERN.match(name):
            errors.append(
                f"{skill_md}: 'name' ({name!r}) must be lowercase alphanumeric with single hyphens"
            )
        if check_dir_name and name != skill_dir.name:
            errors.append(
                f"{skill_md}: 'name' ({name!r}) must match directory name ({skill_dir.name!r})"
            )

    if not description:
        errors.append(f"{skill_md}: frontmatter missing required 'description' field")
    elif len(description) > MAX_DESCRIPTION_LENGTH:
        errors.append(
            f"{skill_md}: 'description' exceeds {MAX_DESCRIPTION_LENGTH} characters"
        )

    if not body:
        errors.append(f"{skill_md}: markdown body is empty")

    return errors


def validate_readme_sync(repo_root: Path, skill_dirs: list[Path]) -> list[str]:
    """Ensure every live skill directory is referenced in README.md."""
    readme = repo_root / "README.md"
    if not readme.is_file():
        return ["README.md not found"]

    readme_text = readme.read_text(encoding="utf-8")
    errors: list[str] = []
    for skill_dir in skill_dirs:
        if skill_dir.name not in readme_text:
            errors.append(
                f"README.md: skill '{skill_dir.name}' is not listed in README.md (Available Skills table)"
            )
    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    skills_root = repo_root / "skills"

    if not skills_root.is_dir():
        print("Error: skills/ directory not found.", file=sys.stderr)
        return 1

    skill_dirs = sorted(
        p for p in skills_root.iterdir() if p.is_dir() and not p.name.startswith(".")
    )

    all_errors: list[str] = []
    if not skill_dirs:
        print("No skills found in skills/ yet (directory is ready).")
    else:
        for skill_dir in skill_dirs:
            all_errors.extend(validate_skill_dir(skill_dir, check_dir_name=True))
        all_errors.extend(validate_readme_sync(repo_root, skill_dirs))

    template_dir = repo_root / "templates" / "skill-template"
    if template_dir.is_dir():
        all_errors.extend(validate_skill_dir(template_dir, check_dir_name=False))

    if all_errors:
        print("Skill validation failed:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_dirs)} skill(s) successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
