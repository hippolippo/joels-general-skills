---
name: skill-name
description: Clear, concise description of what this skill does and when an agent should use it (include key trigger phrases and contexts).
---

# Skill Name

Brief overview of the goal and why this skill produces better results than a standard prompt.

## When to Use

- Describe the specific scenarios or user requests that should trigger this skill.
- List any prerequisites or environments where it applies.

## Instructions

1. **First step**: Give clear, actionable, step-by-step instructions.
2. **Second step**: Keep instructions agent-agnostic (avoid hardcoding proprietary tool names when standard shell commands or generic actions work).
3. **Verification**: Define what "done" looks like and how the agent should verify its work.

## Guidelines & Pitfalls

- Call out common edge cases, constraints, or mistakes to avoid.
- Keep `SKILL.md` focused and concise; place large reference docs in `references/` or helper scripts in `scripts/`.
