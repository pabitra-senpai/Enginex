# Changelog

All notable changes to Enginex are recorded here. Versioning follows semantic versioning.

## 1.0.1

### Fixed
- Templates now ship with the `enginex` skill (`skills/enginex/templates/`) instead of a repository-root folder, so template references keep working after installation. Updated the four references in `enginex`, `enginex-discovery`, and `enginex-architecture`.
- `install.sh` refuses `--target /` instead of deleting into the filesystem root.

### Added
- `install.sh --opencode` installs to `${XDG_CONFIG_HOME:-~/.config}/opencode/skill`.
- CI workflow that runs the validator, shellcheck, and installer and packager smoke tests.
- `SECURITY.md`.
- iOS skill: project layout, `xcodebuild` verification, and privacy manifest guidance.

### Changed
- Validator now rejects YAML-unsafe frontmatter, checks image links, empty `references/` directories, template paths inside the installed tree, skill-map coverage, and README skill-table drift.
- README and INSTALL document the OpenCode install path and the new CI checks.

## 1.0.0

### Added
- Central router skill `enginex` with the 10-phase lifecycle, task sizing, routing, hard rules, verification honesty scale, and final report contract.
- Core skills: discovery, architecture, app-logic, frontend-ux, backend-data, performance, security, testing, debugging, release-ops, project-update.
- Platform skills: Android, iOS, web, desktop and cross-platform, chat bots, browser extensions.
- Reference documents, templates, and three worked examples.
- Tooling: repository validator (including English-only check), skill packager, and installer.
