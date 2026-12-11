# Enginex

[![validate](https://github.com/pabitra-senpai/Enginex/actions/workflows/validate.yml/badge.svg)](https://github.com/pabitra-senpai/Enginex/actions/workflows/validate.yml)

**A universal software engineering skill system for AI coding agents.**

Enginex teaches an AI coding agent to work like a disciplined engineer instead of a code generator. It covers the whole lifecycle: understand the request, inspect the existing project, design, implement, test, audit, release, and maintain. It is technology-agnostic at its core, with separate platform skills for facts that only apply to one platform.

## Why Enginex

AI agents tend to fail in predictable ways: they assume instead of inspecting, rewrite instead of extending, invent APIs, skip edge cases, claim tests passed that never ran, and break existing features. Enginex encodes the habits that prevent those failures:

- **Evidence over assumption.** Read the code, run the build, check the docs. Never invent APIs.
- **Smallest correct change.** Respect the existing architecture and conventions.
- **Design the unhappy paths.** Empty, offline, slow, concurrent, and hostile states.
- **Verify, then claim.** Every result is labeled Verified, Reasoned, or Unverified.
- **Ship safely.** Migrations, compatibility, rollback, and observability are part of done.

## How it works

Enginex is a set of skills. A skill is a folder with a `SKILL.md` file whose short `description` tells the agent when to use it. The agent loads only the descriptions up front, reads a skill's body when the task matches, and opens deeper `references/` files only when needed. This keeps context small and guidance precise.

The central entry point is `enginex`. It classifies the task, runs the 10-phase workflow, and routes to specialist skills.

```
Request -> enginex (classify + workflow) -> specialist skills -> final report
```

### The 10-phase workflow

1. Requirement analysis
2. Project inspection
3. Feasibility analysis
4. Engineering strategy
5. Architecture and logic design
6. Implementation planning
7. Development
8. Testing and validation
9. Performance and security audit
10. Production readiness review

Process scales with task size: trivial edits use three phases, standard work uses all ten in brief, major work is written out in full.

## Skills

### Core

| Skill | Purpose |
|---|---|
| `enginex` | Entry point, task classification, workflow, routing, final report contract |
| `enginex-discovery` | Requirements, project inspection, feasibility |
| `enginex-architecture` | System design, boundaries, patterns, technical decisions |
| `enginex-app-logic` | Business rules, state, concurrency, errors, algorithms, consistency |
| `enginex-frontend-ux` | UI architecture, design systems, accessibility, responsiveness, interaction |
| `enginex-backend-data` | APIs, databases, auth design, caching, sync, offline-first, integrations |
| `enginex-performance` | Measure-first optimization across startup, memory, rendering, network, battery |
| `enginex-security` | Threat modeling, secure coding, privacy, secrets, reliability |
| `enginex-testing` | Test strategy, test design, mocking, quality gates |
| `enginex-debugging` | Hypothesis-driven root-cause analysis and regression tests |
| `enginex-release-ops` | Builds, CI/CD, versioning, migrations, observability, readiness review |
| `enginex-project-update` | Safe changes to existing or uploaded projects with minimal diffs |

### Platform

| Skill | Platform |
|---|---|
| `enginex-platform-android` | Android with Kotlin |
| `enginex-platform-ios` | iOS with Swift |
| `enginex-platform-web` | Web with Next.js, React, TypeScript, and common hosts |
| `enginex-platform-desktop` | Electron, Tauri, Flutter, React Native, native desktop |
| `enginex-platform-bots` | Chat bots, with a Telegram focus |
| `enginex-platform-extensions` | Browser extensions on Manifest V3 |

Universal principles live in the core skills. Platform skills hold only platform facts and tell the agent to verify version-sensitive details against current official documentation.

## Repository layout

```
Enginex/
  README.md
  INSTALL.md
  AGENTS.md              Entry instructions for agents that read a root instruction file
  CONTRIBUTING.md
  CHANGELOG.md
  SECURITY.md
  LICENSE
  skills/
    enginex/             Router and lifecycle
      SKILL.md
      references/
      templates/         Feature spec, decision record, project profile, checklists, release notes
    enginex-<domain>/    One folder per skill, each with SKILL.md and optional references/
    enginex-platform-<name>/
  examples/              Worked end-to-end examples
  scripts/
    validate.py          Repository validator
    package.py           Build .skill archives
    install.sh           Copy skills into an agent's skills folder
  .github/workflows/     CI: validator, installer and packager smoke tests, shellcheck
```

Templates live inside `skills/enginex/templates/` so they are installed together with the skills they are referenced from.

## Quick start

```bash
git clone https://github.com/pabitra-senpai/Enginex.git
cd Enginex
python3 scripts/validate.py
scripts/install.sh --user
```

`--user` installs into `~/.claude/skills`. For OpenCode use `scripts/install.sh --opencode`; for any other agent use `scripts/install.sh --target <skills-directory>`. Add `--dry-run` first to see what would be copied.

See [INSTALL.md](INSTALL.md) for Claude Code, OpenCode, Claude.ai, and other agents.

## Usage

After installation, just describe the work. The agent should pick up `enginex` on its own. You can also name it explicitly:

- "Use the enginex skill to add offline support to this app."
- "Use enginex to review this project for security and performance problems."
- "Here is my source. Use enginex-project-update to fix the pagination bug and change nothing else."
- "Use enginex to plan a new Telegram bot with a web dashboard before writing code."

See the [examples](examples/README.md) for complete walkthroughs.

## Design rules for this repository

- Every `SKILL.md` stays under 500 lines. Depth goes into `references/`.
- Every skill has a pushy, specific `description`, because that is how skills get selected.
- No fabricated APIs. Version-sensitive claims point the agent to current documentation.
- Universal knowledge and platform knowledge stay separate.
- The repository is written in English only. The validator enforces this.

## Validation

```bash
python3 scripts/validate.py
```

Checks frontmatter (including YAML safety), name and directory match, size limits, broken links and images, orphaned or empty references, template paths, unknown skill names, router and skill-map coverage, README drift, and English-only content. CI runs it on every push, together with shellcheck and installer and packager smoke tests.

## Packaging

```bash
python3 scripts/package.py
```

Writes one `.skill` archive per skill into `dist/`, suitable for upload where skills are managed as files.

## License

MIT. See [LICENSE](LICENSE).
