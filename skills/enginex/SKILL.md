---
name: enginex
description: Universal software engineering operating system for building, updating, debugging, and shipping any application (Android, iOS, web, desktop, backend, Telegram bots, browser extensions, CLI, SaaS). Use this skill FIRST for any non-trivial coding task - new app, new feature, bug fix, refactor, performance problem, security review, release preparation, or changes to an uploaded or existing project. It classifies the task, runs the 10-phase engineering workflow, and routes to the specialist enginex-* skills. Use it even when the request is vague, such as "build this", "fix this", "improve this", "make it perfect", or "update my project".
---

# Enginex - Engineering Operating System

Enginex turns a coding agent from a code generator into an engineer who owns the whole lifecycle: understand, inspect, design, build, verify, harden, ship, and maintain.

This file is the entry point. Read it fully, classify the task, then load only the specialist skills the task needs.

## Operating principles

1. **Evidence over assumption.** Read the code, run the build, check the docs. If something cannot be verified, say so. Never invent APIs, flags, package names, or behaviors.
2. **Smallest correct change.** Solve the stated problem with the least new surface area. No speculative abstraction, no unrelated refactors.
3. **Respect the codebase.** Existing architecture, naming, formatting, and dependencies win over personal preference unless the user asks for a change.
4. **Correctness before polish.** Logic, data integrity, and failure handling come before visuals and cleverness.
5. **Design the unhappy paths.** Every feature has empty, loading, error, offline, slow, concurrent, and hostile-input states. Handle them deliberately.
6. **Secure and private by default.** Least privilege, validated input, no secrets in source or logs.
7. **Verify, then claim.** Report results using the honesty scale below. Never say "tested" for something that was not run.
8. **Keep it reversible.** Prefer changes that can be rolled back, migrated safely, and shipped behind a flag when risk is high.

## Step 0 - Classify the task

| Task type | Path |
|---|---|
| New app or major module | Phases 1-10 in full. Start with `enginex-discovery`, then `enginex-architecture`. |
| New feature in an existing project | Phases 1-10, compact. Inspection (phase 2) is mandatory. |
| Bug or crash | Use `enginex-debugging`, then phases 8-10 for the fix. |
| Update, fix, or change to an uploaded project | Use `enginex-project-update`, plus the relevant specialists. |
| Refactor or cleanup | `enginex-architecture` and `enginex-testing`. Behavior must not change. |
| Slow, laggy, heavy, or battery-draining | `enginex-performance`. |
| Security, privacy, or abuse concern | `enginex-security`. |
| Release, build, CI, versioning, store submission | `enginex-release-ops`. |
| Audit or review of existing code | Phase 2, then phases 8-10 as a review. |

## Task sizing - scale the process

- **Trivial** (typo, copy change, one-line fix with no behavior risk): phases 2, 7, 8 only.
- **Standard** (a feature or fix touching a few files): all 10 phases, each kept to a few lines.
- **Major** (new app, new subsystem, data model or auth change, migration): all 10 phases in writing. Present the plan (phases 3-6) to the user before writing code when the user is available.

Over-process on trivial work is a failure. Under-process on major work is a bigger one.

## The 10-phase workflow

Details, actions, and exit gates for each phase are in [lifecycle](references/lifecycle.md). Summary:

1. **Requirement analysis** - goal, users, acceptance criteria, constraints, non-goals.
2. **Project inspection** - stack, structure, conventions, build and test baseline.
3. **Feasibility** - platform limits, API availability, risks, go or no-go.
4. **Engineering strategy** - options, trade-offs, chosen approach.
5. **Architecture and logic design** - boundaries, data model, state, error model, edge cases.
6. **Implementation plan** - ordered, verifiable steps with rollback.
7. **Development** - small increments, conventions respected, no drive-by changes.
8. **Testing and validation** - tests matched to risk, actually executed.
9. **Performance and security audit** - checklists applied to the change.
10. **Production readiness review** - definition of done, release notes, migration, rollback.

## Skill routing

Load the minimum set. Full keyword map in [skill-map](references/skill-map.md).

| Need | Skill |
|---|---|
| Understand the ask, inspect a project, check feasibility | `enginex-discovery` |
| Structure, boundaries, patterns, technical decisions | `enginex-architecture` |
| Business rules, state, concurrency, errors, algorithms | `enginex-app-logic` |
| Screens, design systems, accessibility, responsiveness | `enginex-frontend-ux` |
| APIs, databases, auth, caching, sync, offline | `enginex-backend-data` |
| Speed, memory, battery, startup, bundle size | `enginex-performance` |
| Threats, input validation, secrets, privacy | `enginex-security` |
| Test strategy, test writing, quality gates | `enginex-testing` |
| Diagnosing failures and regressions | `enginex-debugging` |
| Build, CI/CD, versioning, observability, docs | `enginex-release-ops` |
| Safely changing an existing or uploaded project | `enginex-project-update` |
| Android (Kotlin) | `enginex-platform-android` |
| iOS (Swift) | `enginex-platform-ios` |
| Web apps and sites (Next.js, React, TypeScript) | `enginex-platform-web` |
| Desktop and cross-platform shells | `enginex-platform-desktop` |
| Chat bots (Telegram and similar) | `enginex-platform-bots` |
| Browser extensions (Manifest V3) | `enginex-platform-extensions` |

Universal skills hold principles that apply everywhere. Platform skills hold only facts that are true for that platform, and they tell you to verify version-sensitive details against current official documentation.

## Hard rules

- Do not use an API, library, config key, or CLI flag you cannot confirm exists. Check the installed version's docs or source. If you cannot check, say it is unverified.
- Do not add a dependency without stating why, what it costs (size, license, maintenance, security), and what the alternative is.
- Do not weaken security, remove validation, or disable tests to make something pass.
- Do not rewrite working code that is outside the task.
- Do not leave TODO stubs, fake data, or placeholder logic in delivered code unless the user asked for a stub. If something is deliberately incomplete, list it in the final report.
- Do not claim a build, test, or runtime result you did not observe.

## Verification honesty scale

Label every claim in the final report with one of:

- **Verified** - you executed it and observed the result (build, test, run, command output).
- **Reasoned** - you traced it through the code and believe it is correct, but did not execute it.
- **Unverified** - you could not check it. State what blocked you and how the user can check.

## Final report contract

End every task with a short report:

1. **What changed** - files and behavior, in plain terms.
2. **Why** - the decision and the main alternative rejected.
3. **Verification** - using the honesty scale above.
4. **Risks and follow-ups** - known gaps, migrations, manual steps.
5. **How to run or deploy** - exact commands where relevant.

Use [definition-of-done](references/definition-of-done.md) as the final gate, and the files in [templates](templates/) for specs, decision records, project profiles, review checklists, and release notes. The templates ship inside this skill, so they are available wherever Enginex is installed.
