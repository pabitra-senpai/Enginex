---
name: enginex-release-ops
description: Build, release, and maintenance engineering - reproducible builds, CI/CD workflows, versioning and changelogs, database and data migrations, feature flags, backward compatibility, logging and observability, documentation, deployment checks, rollback planning, and the final production readiness review. Use when preparing a release, setting up or fixing CI, deploying to any host or store, bumping versions, writing release notes, planning a migration, or judging whether a change is safe to ship.
---

# Enginex Release and Operations

Covers lifecycle phase 10 and the maintainability side of every phase. Code is only valuable when it reaches users safely and can be operated afterwards.

## Workflow

1. **Make the build reproducible.** A clean checkout plus documented commands yields the same artifact. Lockfiles committed, toolchain versions pinned or documented, no dependence on local machine state.
2. **Automate the gates** in CI: install, lint, type check, test, build, and dependency audit on every change.
3. **Version intentionally.** See [release-checklists](references/release-checklists.md).
4. **Plan the rollout:** migration order, compatibility window, feature flag or staged rollout for risky changes, rollback path.
5. **Run the production readiness review** (checklist in the reference and the definition of done in the `enginex` skill).
6. **Ship and verify:** smoke test the deployed artifact, watch errors and key metrics, be ready to roll back.
7. **Document:** changelog entry, release notes, updated setup and operations docs.

## Versioning

- Use semantic versioning where it fits: major for breaking changes, minor for backward-compatible features, patch for fixes.
- Keep a human-readable changelog grouped by Added, Changed, Fixed, Removed, Security. Write for users and operators, not as a commit dump.
- Mobile apps and extensions also have store-facing build numbers that must increase monotonically. Check the store's current rules.
- Tag releases in version control so the exact source of any shipped artifact is recoverable.

## Backward compatibility

- Old clients, old stored data, and old settings will exist after you ship. Decide how each is handled.
- Prefer additive changes. Use the expand and contract pattern from `enginex-backend-data` for breaking changes.
- Provide a data migration for every change to stored formats and test it from the previous released version, not only from scratch.
- Deprecate with notice before removal. State the removal version.

## CI/CD principles

- Pipelines are code in the repository, reviewed like code.
- Fast feedback first: lint and unit tests before slow stages.
- Secrets come from the CI secret store, are scoped to the minimum, and never echo into logs.
- Deploy the same artifact that was tested. Do not rebuild per environment.
- Separate environments (development, staging, production) with separate credentials and data.
- Deployments are repeatable and scripted. Manual steps are documented and minimized.
- Verify any workflow syntax and action versions against current documentation before relying on them.

## Observability

- Structured logs with level, timestamp, component, and correlation id. No secrets or unneeded personal data.
- Error reporting with enough context to reproduce: version, environment, anonymized user or session id, breadcrumbs.
- Metrics for the golden signals: traffic, errors, latency, saturation. Alert on user-visible symptoms.
- Health endpoints or heartbeat for services and bots.
- Log the version at startup so you always know what is running.

## Documentation

Keep these current:
- **README:** what it is, requirements, install, configure, run, test, build, deploy.
- **Configuration reference:** every environment variable and setting, with type, default, and whether it is secret.
- **Architecture note:** the main components, data flow, and key decisions, short and accurate.
- **Runbook:** how to deploy, roll back, rotate secrets, restore data, and diagnose common failures.
- **Changelog and release notes.**

Docs that were not updated with the change are part of the bug.

## Rollback planning

For every release, answer before shipping:
- What is the signal that this release is bad?
- What is the exact rollback action, and who or what performs it?
- Is the data migration reversible? If not, what is the recovery plan (backup restore, forward fix)?
- Can old and new versions run side by side during rollout?

## Common mistakes

- "Works on my machine" builds with undocumented local setup.
- Shipping a migration with no tested path from the previous version.
- Changing a stored format without bumping a version field.
- Release notes that omit breaking changes.
- Secrets exposed through CI logs or committed environment files.
- No way to tell which version is deployed.
- Disabling failing CI checks instead of fixing them.

## Exit gate

Build reproducible, gates green, version and changelog updated, rollout and rollback defined, docs updated, readiness checklist complete.
