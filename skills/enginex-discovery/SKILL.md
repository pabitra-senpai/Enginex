---
name: enginex-discovery
description: Requirement analysis, existing-project inspection, and technical feasibility checking before any code is written. Use at the start of every new app, feature, or change, and whenever the request is vague, the project is unfamiliar, an uploaded source tree needs to be understood, or a platform, API, or library capability must be confirmed. Produces acceptance criteria, a Project Profile, and a go or no-go feasibility verdict.
---

# Enginex Discovery

Covers lifecycle phases 1-3: requirement analysis, project inspection, and feasibility. Most expensive engineering mistakes are decided here.

## When to use

- A new app, feature, or change is requested.
- The request is vague or contains hidden decisions.
- You are about to work in code you have not read.
- The feature depends on an external API, platform capability, or library you have not confirmed.

Skip or shrink this skill only for trivial edits.

## Part 1 - Requirement analysis

Produce a short spec using `../enginex/templates/feature-spec.md`:

1. **Goal** - one or two sentences: who needs what, and why.
2. **Acceptance criteria** - observable behaviors. Each must be testable. Bad: "works well". Good: "Given no network, opening the list shows cached items and an offline banner".
3. **Constraints** - platforms and versions, performance targets, offline needs, privacy or compliance rules, budget, hosting limits, existing stack.
4. **Non-goals** - what you will not do in this change.
5. **Assumptions** - every gap you filled yourself.
6. **Open questions** - only the blocking ones.

Question policy: ask the user when a wrong guess would waste significant work or cause data loss. Otherwise state the assumption and proceed. Ask at most a few questions at once, and make them answerable in one line.

Hidden-requirement prompts to run through every spec:
- Who are the users and what are their roles and permissions?
- What data is created, where is it stored, how long is it kept, who can delete it?
- What happens on first run, on empty data, on failure, on upgrade from an older version?
- What scale is realistic: tens, thousands, or millions of items or users?
- Which languages and locales, accessibility needs, and device classes matter?
- What must work offline or on a poor connection?

## Part 2 - Project inspection

Follow the procedure in [inspection-playbook](references/inspection-playbook.md). In short:

1. Read the manifest and build files first (package manager files, Gradle, Xcode project, config files).
2. Read the entry points and the router or navigation graph.
3. Map directories and the dependency direction between modules.
4. Read two or three existing features end to end and note the pattern they share.
5. Read the tests, CI config, and README for the official way to build and run.
6. Run the baseline: install, build, test. Record pre-existing failures.

Output a **Project Profile**:

```
Stack:        <language, framework, versions>
Build/Run:    <commands that work>
Structure:    <key directories and their roles>
Patterns:     <state management, data access, error handling, styling>
Conventions:  <naming, formatting, file layout>
Tests:        <framework, location, current pass/fail baseline>
Where change belongs: <files or modules>
Similar feature to mirror: <path>
Risks in the area: <fragile code, missing tests, coupling>
```

Rules:
- Treat an uploaded source tree as the truth. Do not assume it matches your memory of a framework's defaults.
- Never judge an architecture as "wrong" and rewrite it because you would have designed it differently. Work within it unless the user asks otherwise.
- If the project has no tests, say so and plan how to verify your change anyway.

## Part 3 - Feasibility

For each external dependency of the plan, confirm:

| Check | How |
|---|---|
| The API, method, or option exists in the version in use | Read the installed package source, type definitions, or version-specific docs |
| Platform allows it | Check permissions, background limits, sandboxing, store policy, browser support |
| Limits fit the need | Rate limits, quotas, payload sizes, timeouts, free-tier ceilings |
| License and terms allow the use | Library license, API terms of service, content rights |
| It can be tested | Sandbox, mock, or test account available |

Verdict format:

```
Verdict: GO | GO WITH CHANGES | NO-GO
Blockers: <list or none>
Risks and mitigations: <list>
Needs user decision: <list or none>
```

If a claimed capability cannot be confirmed, mark it **Unverified** and design the code so the unknown part is isolated behind one small interface.

## Common mistakes

- Starting to code from a one-line request.
- Treating assumptions as facts and never telling the user.
- Reading only the file to be changed, and missing the pattern used everywhere else.
- Skipping the baseline build, then blaming old failures on new code.
- Trusting memory of an API instead of the installed version.
- Proposing a rewrite when an extension of the existing structure would do.

## Exit gate

Acceptance criteria written, Project Profile written, feasibility verdict stated. Then continue with `enginex-architecture`.
