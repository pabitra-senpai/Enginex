# Installing Enginex

Enginex skills are plain folders with a `SKILL.md`. Install them wherever your agent reads skills from.

## Requirements

- Python 3.8 or newer for the validation and packaging scripts (standard library only).
- Bash for the install script, or copy folders manually.

## Claude Code

Personal (all projects):

```bash
scripts/install.sh --user
```

This copies every skill to `~/.claude/skills/`.

Single project:

```bash
scripts/install.sh --project /path/to/your/project
```

This copies the skills to `<project>/.claude/skills/`, so they can be committed with the project.

Manual alternative: copy the folders inside `skills/` into one of those directories.

Preview without copying:

```bash
scripts/install.sh --user --dry-run
```

Check the current Claude Code documentation if the skills directory location differs in your version.

## OpenCode

```bash
scripts/install.sh --opencode
```

This copies every skill to `${XDG_CONFIG_HOME:-~/.config}/opencode/skill/`, where OpenCode discovers `<name>/SKILL.md`. Use `--project <directory>` for a project-local install instead, or `--target` if your configuration uses a different skills directory. A project-local `AGENTS.md` still works alongside the skills.

Restart the session after installing; OpenCode reads skill descriptions when a session starts.

## Claude.ai and other places that accept skill files

1. Build the archives:

   ```bash
   python3 scripts/package.py
   ```

2. Upload the `.skill` files from `dist/` where your account manages skills. Upload at least `enginex.skill`, and add the specialist skills you want.

Menu names and availability depend on your plan and the current product, so check the current Claude documentation.

## Agents that read a root instruction file

Some coding agents read a project-level instruction file instead of skill folders. Copy `AGENTS.md` from this repository to the root of your project, and place the `skills/` folder where the agent can read it (for example, keep a copy in the project or reference this repository). The file instructs the agent to start from `skills/enginex/SKILL.md` and to load specialist skills on demand.

Check your agent's documentation for the exact filename and location it expects.

## Updating

```bash
git pull
python3 scripts/validate.py
scripts/install.sh --user      # or --opencode, --project, --target
```

The installer replaces folders with the same skill names. Other skills are left untouched.

## Verifying the installation

Ask your agent: "Which Enginex skills are available?" It should list the skills from the table in the README. Then try a small real task, such as "Use enginex to review this file for edge cases."

## Troubleshooting

| Problem | Check |
|---|---|
| The agent never uses Enginex | Confirm the folders are in the agent's skills directory and each contains `SKILL.md`. Restart the session. Mention `enginex` by name in the request. |
| Validation fails | Read the listed problems. Typical causes: a name that does not match the folder, a broken link, or non-English text. |
| Skills load but feel generic | Name the skill and the task type explicitly, and provide the project source so inspection has material to work with. |
