# Contributing to Enginex

Enginex is only useful if it is accurate, specific, and compact. Contributions should make agents more correct, not just more verbose.

## Principles

- **Actionable over descriptive.** Every instruction should change what an agent does. Remove advice that is obvious or generic.
- **Accurate over exhaustive.** Do not state facts you cannot support. For version-sensitive platform details, tell the agent to verify against current documentation instead of hard-coding numbers that may change.
- **Universal versus platform.** Principles that hold everywhere go in core skills. Platform facts go in `enginex-platform-*` skills.
- **Progressive disclosure.** Keep `SKILL.md` under 500 lines. Move depth into `references/` and link to it with guidance on when to read it.
- **English only.** All content is English. The validator rejects other scripts.

## Skill structure

```
skills/<skill-name>/
  SKILL.md            required: frontmatter (name, description) plus instructions
  references/         optional: deeper material, each file linked from SKILL.md
  templates/          optional: fill-in documents the skill refers to
```

Templates referenced by more than one skill live in `skills/enginex/templates/`, because the router is installed with every setup. Reference them from other skills as `../enginex/templates/<file>.md`. The validator rejects a template reference that does not resolve or that points outside `skills/`.

Frontmatter rules:

- `name` equals the folder name. Lowercase letters, digits, hyphens.
- `description` states what the skill does and when to use it, in specific trigger terms. It is the main signal for skill selection, so make it concrete and slightly assertive about when it applies. Maximum 1024 characters.

Body guidelines:

- State the workflow, the checklists, the common mistakes, and the exit gate.
- Include "when not to" guidance where overuse is a risk.
- Use tables for decisions and checklists for verification.
- Reference other skills by name in backticks, for example `enginex-testing`. The validator checks that they exist.

## Adding a new skill

1. Create `skills/<name>/SKILL.md` with frontmatter.
2. Add references if the body would exceed about 300 lines, and link them from `SKILL.md`.
3. Add the skill to the routing table in `skills/enginex/SKILL.md` and to `skills/enginex/references/skill-map.md`.
4. Add it to the tables in `README.md`.
5. Run `python3 scripts/validate.py` and `shellcheck scripts/*.sh`.
6. Add a line to `CHANGELOG.md`.

Continuous integration runs the validator, a shellcheck pass, and smoke tests for the installer and packager on every push and pull request, so a missing README row or a dead template reference fails the build.

## Quality bar for changes

- Would an agent following this behave measurably better on a real task?
- Is every claim true for the stated scope?
- Is anything duplicated that already lives in another skill? Link instead.
- Does it avoid pushing agents toward overengineering?

## Commit messages

Short imperative subject line in English, for example `Add retry guidance to app-logic skill`.
