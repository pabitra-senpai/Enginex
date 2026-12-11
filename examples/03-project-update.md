# Example 3: Update an uploaded project

**Request:** User uploads `my-app.zip` and says "Add a dark mode toggle and fix the broken pagination. Keep everything else the same."
**Task type:** Update of an uploaded project.
**Skills loaded:** `enginex`, `enginex-project-update`, `enginex-discovery`, `enginex-frontend-ux`, `enginex-testing`, `enginex-platform-web`.

## Intake

- No statement that this is a new version of an earlier project, so it is treated as a new project. Earlier context is not assumed.
- Unpacked and profiled: Next.js with TypeScript, design tokens defined in one theme file, a settings page, a paginated list component, tests present for the list logic.
- Baseline: install and build pass. Two pre-existing lint warnings recorded so they are not blamed on the change.

## Plan (smallest change set)

1. Dark mode: add a dark token set to the existing theme file and a toggle that stores the choice and respects the system preference on first load. Reuse the existing settings page layout. No new dependency.
2. Pagination: reproduce the bug (last page shows duplicate items because the page offset is computed from a one-based page number). Fix the offset calculation in the list logic. Add a test for the boundary pages.
3. Do not touch: routes, API shape, existing visual design in light mode, dependencies, build config.

## Verification

- Build passes. Existing and new tests pass (Verified, commands and output recorded).
- Dark theme contrast checked against the token values (Reasoned from computed ratios). Visual check in a browser not available in the environment (Unverified, instructions provided).

## Delivery

- Only changed and new files, in the original folder structure, in `my-app-update.zip`, plus a list of changed paths.
- Found but not fixed: an unused dependency in `package.json`.
- Project-specific apply commands (change into the project directory, pull, unzip over it, check status, add, commit, push) and the credential-safety note, with no token in any command.
