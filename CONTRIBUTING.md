# Contributing to Joel's General Skills

All human contributors and AI agents **must** follow these strict guidelines when adding or modifying skills. Pull requests that violate any requirement below will fail automated validation.

> **AI Agents**: You are required to read and obey [AGENTS.md](AGENTS.md) before making any changes.

---

## Mandatory Requirements

### 1. Directory & Naming

- Every skill **must** be placed at `skills/<skill-name>/SKILL.md`.
- `<skill-name>` **must** match `^[a-z0-9]+(-[a-z0-9]+)*$` (lowercase letters, digits, single hyphens, max 64 characters).
- Never place templates or work-in-progress drafts inside `skills/`. Copy from [`templates/skill-template`](templates/skill-template/SKILL.md).

### 2. `SKILL.md` Specification

- **YAML Frontmatter** is required at the top of `SKILL.md`:
  ```yaml
  ---
  name: my-skill
  description: Third-person summary of what this skill does and when to trigger it.
  ---
  ```
- `name` **must** exactly match the parent directory name.
- `description` **must** be non-empty, <= 1024 characters, and include clear trigger contexts.
- `SKILL.md` **must not** exceed **500 lines**. Move large docs into `references/` and helper scripts into `scripts/`.

### 3. Cross-Agent Portability

Skills must work across **Antigravity, Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, and Windsurf**:

- Do **not** reference proprietary tool names when standard shell commands or generic file actions work.
- Do **not** hardcode agent-specific directories or slash commands as requirements.
- Scripts in `scripts/` must rely only on standard POSIX shell/bash or Python 3 standard library unless dependencies are explicitly documented and justified.

### 4. Security & Hygiene

- Never commit secrets, tokens, personal paths, or internal hostnames.
- Never instruct an agent to skip safety checks or execute destructive commands without confirmation.

### 5. `README.md` Sync

- Every skill in `skills/` **must** have a matching entry in the [Available Skills](README.md#available-skills) table in `README.md`.

---

## Automated Validation

Run the validator locally before committing or opening a PR:

```bash
python3 scripts/validate_skills.py
```

The validator checks:
1. Frontmatter presence, `name` format, directory-name match, and `description` length.
2. Non-empty markdown body and <= 500-line limit on `SKILL.md`.
3. `README.md` synchronization for every skill in `skills/`.

## Pull Request Process

1. Branch from `main`.
2. Add or update your skill under `skills/<skill-name>/`.
3. Update `README.md` if adding, renaming, or removing a skill.
4. Run `python3 scripts/validate_skills.py` and ensure it exits `0`.
5. Open a pull request using the PR template.
