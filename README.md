# Joel's General Skills

> A curated collection of reusable [Agent Skills](https://agentskills.io) that solve everyday problems better than a standard prompt.

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Open%20Standard-blue)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## Table of Contents

- [Installation](#installation)
  - [Quick Install (Recommended)](#quick-install-recommended)
  - [Manual Installation](#manual-installation)
- [Available Skills](#available-skills)
- [Agent Compatibility](#agent-compatibility)
- [Skill Structure](#skill-structure)
- [Creating a Skill](#creating-a-skill)
- [Contributing](#contributing)
- [License](#license)

---

## Installation

All skills in this repository follow the open **[Agent Skills](https://agentskills.io)** specification, making them portable across major AI coding agents and assistants.

### Quick Install (Recommended)

Use the [`skills`](https://github.com/vercel-labs/skills) CLI to install skills into any supported agent automatically:

```bash
# Interactive install (choose skills and target agents)
npx skills add hippolippo/joels-general-skills

# Install a specific skill globally
npx skills add hippolippo/joels-general-skills --skill <skill-name> -g

# Install all skills into the current project
npx skills add hippolippo/joels-general-skills --all
```

### Manual Installation

You can also clone the repository and copy (or symlink) any skill directory from `skills/<skill-name>` into your agent's skills folder:

```bash
git clone https://github.com/hippolippo/joels-general-skills.git
```

Then copy or symlink `skills/<skill-name>` to your preferred location (see [Agent Compatibility](#agent-compatibility) for paths).

---

## Available Skills

| Skill | Description | Path |
| :--- | :--- | :--- |
| **infographic-designer** | Designs publication-grade, non-AI-looking HTML infographics exported to high-DPI PNG and vector PDF, with multi-page site crawling, Python image preprocessing, vision iteration, and an adversarial review loop. | [`skills/infographic-designer`](skills/infographic-designer/SKILL.md) |

---

## Agent Compatibility

Skills are written to be agent-agnostic and work across all major agents that support the `SKILL.md` standard:

| Agent | Project Path | Global Path |
| :--- | :--- | :--- |
| **Antigravity** | `.agents/skills/<skill-name>/` | `~/.gemini/config/skills/<skill-name>/` |
| **Claude Code** | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` |
| **OpenAI Codex** | `.agents/skills/<skill-name>/` | `~/.codex/skills/<skill-name>/` |
| **Cursor** | `.cursor/skills/<skill-name>/` | `~/.cursor/skills/<skill-name>/` |
| **Gemini CLI** | `.gemini/skills/<skill-name>/` | `~/.gemini/skills/<skill-name>/` |
| **GitHub Copilot** | `.github/skills/<skill-name>/` | `~/.copilot/skills/<skill-name>/` |
| **OpenCode** | `.opencode/skills/<skill-name>/` | `~/.config/opencode/skills/<skill-name>/` |
| **Windsurf** | `.windsurf/skills/<skill-name>/` | `~/.codeium/windsurf/skills/<skill-name>/` |

---

## Skill Structure

Each skill lives in its own directory under `skills/` and must contain a `SKILL.md` file with YAML frontmatter:

```text
skills/
└── my-skill/
    ├── SKILL.md          # Required: metadata (name, description) + instructions
    ├── scripts/          # Optional: executable helper scripts
    ├── references/       # Optional: detailed reference docs loaded on demand
    └── assets/           # Optional: templates, schemas, or static files
```

Minimal `SKILL.md` frontmatter:

```yaml
---
name: my-skill
description: What this skill does and when the agent should activate it.
---
```

---

## Creating a Skill

1. Copy the starter template:
   ```bash
   cp -r templates/skill-template skills/<your-skill-name>
   ```
2. Edit `skills/<your-skill-name>/SKILL.md`:
   - Set `name` to match the directory name (lowercase letters, numbers, and hyphens only).
   - Write a clear, trigger-rich `description` so agents know when to load the skill.
   - Keep instructions concise, actionable, and compatible across agents.
3. Add the new skill to the [Available Skills](#available-skills) table in this README.
4. Validate your skill locally before committing:
   ```bash
   python3 scripts/validate_skills.py
   ```

---

## Contributing

Contributions, improvements, and new skills are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on authoring cross-agent skills and submitting pull requests.

---

## License

This project is licensed under the [MIT License](LICENSE).
