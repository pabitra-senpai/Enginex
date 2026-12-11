# Agent Instructions: Enginex

This repository contains the Enginex engineering skill system. When working on any software task in a project that includes these skills, follow this file.

## Start here

1. Read `skills/enginex/SKILL.md`. It defines the operating principles, task classification, the 10-phase workflow, skill routing, hard rules, and the final report contract.
2. Classify the task and size it (trivial, standard, major).
3. Load only the specialist skills the task needs from `skills/`. Use `skills/enginex/references/skill-map.md` to choose.
4. Open files under each skill's `references/` only when the skill tells you to.

## Non-negotiable rules

- Inspect the existing project before changing it. Follow its architecture and conventions.
- Make the smallest correct change. Do not rewrite or reformat unrelated code.
- Never invent APIs, packages, flags, or behaviors. Verify against the installed version or current documentation, or mark the item Unverified.
- Handle empty, error, offline, slow, concurrent, and hostile-input cases.
- Never put secrets in source, logs, or client bundles.
- Run the build and tests when the environment allows. Never claim a result you did not observe.
- End every task with the final report: what changed, why, verification (Verified, Reasoned, Unverified), risks, and how to run or deploy.

## Language

All repository content, code comments, documentation, and commit messages in this repository are written in English only.

## Maintaining this repository

Before committing changes to Enginex itself, run:

```bash
python3 scripts/validate.py
```

and follow [CONTRIBUTING.md](CONTRIBUTING.md).
