# Security Policy

## Scope

Enginex is documentation and tooling: Markdown skills, a Python validator and packager, and a Bash installer. It runs no services and handles no user data. Reports that matter most are:

- A skill instructing an agent to do something unsafe (leak secrets, weaken validation, disable tests, run unverified destructive commands).
- A command or script in this repository that can damage a user's machine or data, including path handling in `scripts/install.sh`.
- Advice that is factually wrong in a way that causes insecurity, such as storing credentials in the wrong place for a platform.

## Reporting

Do not open a public issue for a security problem. Report it privately through GitHub's "Report a vulnerability" advisory form on this repository. Include the file, the section, and what an agent or user would do wrongly because of it.

Expect an acknowledgement within a few days. Fixes ship as a normal release with a note in `CHANGELOG.md`; reporters are credited unless they ask otherwise.

## Not in scope

- Vulnerabilities in third-party agents, editors, or platforms that load these skills.
- The security posture of projects that use Enginex. Those projects own their own threat model; `skills/enginex-security` helps them build one.
