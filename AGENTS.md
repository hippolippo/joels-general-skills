# AGENTS.md — Mandatory Rules for AI Agents

All AI coding agents working in `joels-general-skills` **MUST** strictly follow these rules. Non-compliant changes will be rejected by CI and must be fixed before finishing.

## 1. Directory & Naming Rules (Mandatory)

- **Live skills location**: Every installable skill **MUST** live at `skills/<skill-name>/SKILL.md`.
- **Templates & docs**: Never place templates, drafts, or examples inside `skills/`. Keep templates in `templates/`.
- **Strict naming**: `<skill-name>` and the frontmatter `name` field **MUST** match exactly and conform to `^[a-z0-9]+(-[a-z0-9]+)*$` (lowercase alphanumeric + single hyphens, max 64 characters).
- **No extra root clutter**: Only put skill-specific helpers in `skills/<skill-name>/scripts/`, `skills/<skill-name>/references/`, or `skills/<skill-name>/assets/`.

## 2. `SKILL.md` Content & Format Rules (Mandatory)

- **Required YAML frontmatter**: Every `SKILL.md` **MUST** start with `---` frontmatter containing:
  - `name`: Exact match to directory name.
  - `description`: Non-empty, max 1024 characters, written in third-person, clearly stating **what** the skill does and **when** an agent should trigger it. Never leave placeholder text.
- **Keep `SKILL.md` focused**: `SKILL.md` **MUST NOT** exceed 500 lines. Move lengthy reference tables, schemas, or examples into `references/`.
- **Actionable structure**: Every skill **MUST** define clear trigger conditions ("When to Use"), step-by-step instructions, and explicit verification / "done" criteria.

## 3. Cross-Agent Portability Rules (Mandatory)

Skills **MUST** work across Antigravity, Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, and Windsurf:

- **NEVER** hardcode proprietary tool names (e.g., `run_command`, `view_file`, `Edit`, `MultiEdit`) when generic instructions ("run in shell", "read the file", "edit the file") suffice.
- **NEVER** hardcode agent-specific paths (e.g., `~/.claude/`, `~/.gemini/`, `.cursor/`) or slash commands unless explicitly marked as an optional agent-specific note.
- **Scripts**: Any script in `scripts/` **MUST** be self-contained, executable, and use standard runtimes (POSIX `sh`, `bash`, or Python 3 stdlib) with no undocumented external dependencies.

## 4. Security & Safety Rules (Mandatory)

- **NEVER** include API keys, tokens, passwords, internal URLs, or personal file paths in any skill or script.
- **NEVER** instruct agents to bypass security checks, disable SSL verification, or run destructive commands without explicit user confirmation.

## 5. README Synchronization (Mandatory)

- Whenever you add, rename, or remove a skill under `skills/`, you **MUST** update the **Available Skills** table in `README.md` in the same change.

## 6. Mandatory Verification Before Finishing

Before completing any task that touches `skills/`, `templates/`, or `README.md`, you **MUST** run:

```bash
python3 scripts/validate_skills.py
```

Do **NOT** finish or report success if validation fails.
