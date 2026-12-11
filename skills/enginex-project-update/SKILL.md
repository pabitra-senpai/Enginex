---
name: enginex-project-update
description: Safely modify an existing or uploaded project - apply fixes, features, redesigns, or updates to a source tree without breaking its architecture. Use whenever the user provides a zip, repository, or source files and asks for changes, an update, a fix, an improvement, or "continue from here", or when a new version of a previously discussed project arrives. Enforces minimal change footprint, architecture preservation, build verification, honest reporting, and delivery of only the changed files with the original folder structure.
---

# Enginex Project Update

Most real work is changing code that already exists. The skill is to change exactly what is needed, keep everything else intact, and prove it.

## Principles

1. **The existing project is the specification.** Its architecture, features, naming, and design are intentional until proven otherwise.
2. **Change only what is necessary.** No rewrites, no drive-by refactors, no reformatting of untouched code, no dependency churn.
3. **Preserve behavior you were not asked to change.** Existing features must still work.
4. **Verify before claiming.** Build and test when the environment allows. Never report a result you did not observe.
5. **Deliver precisely.** Give back what changed, in a form that is easy to apply.

## Workflow

1. **Identify what you received.**
   - Is this a new project, or an updated version of one already in the conversation? If the user did not say it is an updated version, treat it as a new project and do not assume the earlier one's context.
   - Unpack and list the tree. Note the stack, scripts, and structure (see `enginex-discovery`).
2. **Understand the request in project terms.** Map each requested change to the files and modules involved. List all places that must change together (UI, logic, data, API, config, docs, tests).
3. **Baseline.** Install and build the untouched project. Record pre-existing failures and warnings so they are not confused with yours.
4. **Plan the smallest change set.** Reuse existing helpers, components, and patterns. If the request seems to demand an architectural change, explain why and choose the least invasive path.
5. **Implement in small steps,** keeping the project buildable. Match surrounding style exactly.
6. **Verify.** Rebuild. Run tests, lint, and type checks. Exercise the changed flow. Re-check adjacent features for regression.
7. **Audit the diff.** Review your own change list. Remove accidental edits, debug code, and unrelated formatting changes. Confirm each changed file is needed.
8. **Deliver** using the rules below, then report.

## What must not change without a reason

- Existing features, routes, screens, public APIs, and stored data formats.
- Architecture, module boundaries, and state management approach.
- Visual design and design tokens, unless the request is about design.
- Dependency set and versions, unless required. If a new dependency is required, justify it.
- Build configuration, signing, CI, and deployment settings, unless the request is about them.
- Files unrelated to the request.

## Handling conflicts and surprises

- **The request contradicts the architecture:** implement it in the way that fits the architecture, and explain the choice.
- **You find an unrelated bug:** do not silently fix it. Report it with file and line, and offer a fix.
- **The existing code is poor:** improve only the part you must touch, and only as far as the task needs. Mention larger concerns in the report.
- **The request is ambiguous:** pick the most conservative reading, state it, and continue. Ask only when a wrong guess would be costly.
- **You cannot build or run:** say exactly why, give the commands the user should run, and mark results as Reasoned or Unverified.

## Delivery rules

- **Provide complete, ready-to-use files** for every file you changed, not fragments that the user must merge by hand, unless the user asks for a diff.
- **Deliver only changed files** (including new files), preserving the original relative folder structure, so the user can copy them over the project. Do not resend the entire source tree for an update.
- If a changed file is deleted or renamed, list it explicitly so the user can remove the old one.
- Put the files where the user can download them, packaged to match the project's folder layout, and also list the changed paths in the message.
- Never include secrets, tokens, or credentials in files or commands. If authentication is needed, tell the user to use their own credential helper or a secure prompt.

## Apply instructions to include

Finish every update with exact, project-specific commands so the user can apply and publish the change. Use the real project folder name and branch. Pattern for a Git project:

```
cd <project-directory>
git pull
unzip -o <changed-files>.zip
git status --short
git add -A
git commit -m "<concise message describing the change>"
git push
```

Then add a short note for authentication failures: if the push is rejected for credentials, sign in through the Git credential manager, the platform CLI login, or an SSH key. Do not place a token inside a command, URL, or source file.

Adapt for the actual setup: a different VCS, a deploy-from-zip host, or a manual file copy.

## Report template

```
Summary:      <one or two sentences>
Changed files: <list with one-line reason each>
New files:     <list or none>
Removed files: <list or none>
Verification:  <Verified / Reasoned / Unverified, with exact commands and results>
Not changed on purpose: <notable things left alone>
Found but not fixed:    <unrelated issues>
Apply commands: <block above>
```

## Common mistakes

- Treating a new upload as a continuation of an old project, or the reverse.
- Rewriting a file wholesale when two functions needed edits.
- Reformatting the whole file so the real change is invisible.
- Upgrading dependencies "while at it".
- Declaring success without running the build.
- Forgetting a companion change (migration, config, docs, types) that the feature needs.
- Delivering fragments the user must stitch together.

## Exit gate

Diff contains only necessary changes, project builds (or the inability is stated), adjacent features checked, delivery and apply commands provided.
