# Project Inspection Playbook

A repeatable procedure for understanding any codebase quickly and accurately.

## Contents

1. Identify the stack
2. Find the entry points
3. Map the structure
4. Learn the pattern
5. Establish the baseline
6. Locate the change
7. Inspection checklist by project type

## 1. Identify the stack

Look for these files at the repository root and in module roots:

| Signal | Meaning |
|---|---|
| `package.json`, lockfile | Node ecosystem. Check `scripts`, `dependencies`, `engines`, framework name and version. |
| `tsconfig.json` | TypeScript. Check `strict`, path aliases, target. |
| `next.config.*`, `app/` or `pages/` | Next.js. The router type (App or Pages) changes how everything works. |
| `requirements.txt`, `pyproject.toml` | Python. Check Python version and framework. |
| `build.gradle(.kts)`, `settings.gradle`, `AndroidManifest.xml` | Android or JVM. Check compile and target SDK, Kotlin version, Compose or Views. |
| `*.xcodeproj`, `Package.swift`, `Podfile` | Apple platforms. |
| `manifest.json` with `manifest_version` | Browser extension. Version 3 or 2 changes the rules. |
| `Dockerfile`, `docker-compose.yml` | Containerized deploy. |
| `vercel.json`, `render.yaml`, workflow files | Deployment target and CI. |

Record exact versions. Behavior differs between major versions.

## 2. Find the entry points

- Web: root layout, route files, middleware, API routes.
- Android: `Application`, launcher `Activity`, navigation graph, `Manifest` components.
- iOS: app entry (`@main`), scene and root view.
- Backend or bot: server bootstrap, router registration, webhook or polling start.
- Extension: manifest background, content scripts, popup, options page.

## 3. Map the structure

Write a one-line role for each top-level directory. Note the dependency direction: who imports whom. Circular or upward imports are findings to report.

## 4. Learn the pattern

Read two or three representative features fully: UI, state, data access, error handling, tests. Extract:

- Where logic lives (UI layer, view models, services, repositories).
- How errors are represented and surfaced.
- How async work and cancellation are done.
- How configuration and secrets are loaded.
- How strings, styles, and assets are organized.

New code must follow the same pattern unless the user asked for a change.

## 5. Establish the baseline

Use the documented commands. If none exist, infer from scripts and CI config.

1. Install dependencies from the lockfile.
2. Build.
3. Run lint and type checks.
4. Run tests.

Record: commands used, pass or fail, and the exact pre-existing failures. If something cannot run in your environment (missing SDK, credentials, device), record that as **Unverified** capability.

## 6. Locate the change

- Search for the feature's nouns and verbs across the code, including strings in UI and logs.
- Trace one user action from input to storage and back.
- List all places that must change together: UI, model, validation, storage, API, docs, tests, configuration.
- Check for duplicated logic that must be kept in sync.

## 7. Inspection checklist by project type

**Web:** router type, server vs client component boundaries, env var usage, data fetching pattern, auth mechanism, build output type (static, server, edge).

**Android:** minimum and target SDK, UI toolkit, DI approach, persistence layer, background work mechanism, permissions in manifest, signing and flavor configuration.

**iOS:** minimum deployment target, UI framework, concurrency approach, persistence, entitlements and capabilities.

**Bot or backend:** transport (webhook or polling), state storage, concurrency model, rate limit handling, secrets loading, deploy target and its limits.

**Extension:** manifest version, permissions and host permissions, service worker lifecycle assumptions, message passing paths, storage areas used.
