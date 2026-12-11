# Enginex Lifecycle - the 10 Phases

Each phase lists its purpose, required actions, and an exit gate. Do not enter the next phase until the gate is satisfied. For Trivial and Standard tasks, keep each phase to one or two lines.

## Contents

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

## 1. Requirement analysis

**Purpose:** Know exactly what "done" means before touching code.

Actions:
- Restate the goal in one or two sentences. Name the user of the feature and the problem it solves.
- Write acceptance criteria as observable behaviors ("When X, the app does Y").
- List constraints: platform, versions, performance targets, offline needs, compliance, deadlines, existing stack.
- List explicit non-goals to stop scope creep.
- Identify ambiguities. Ask the user only about blocking ones. For the rest, state an assumption and continue.

Exit gate: acceptance criteria exist and assumptions are written down.

## 2. Project inspection

**Purpose:** Understand what exists before adding to it. See `enginex-discovery`.

Actions:
- Identify language, framework, versions, package manager, build system, and entry points.
- Map the directory structure and the dependency direction between modules.
- Note conventions: naming, error handling, state management, styling, logging, test style.
- Find where the change belongs. Find similar existing features and mirror their structure.
- Establish a baseline: install, build, and run tests before changing anything. Record pre-existing failures so they are not blamed on your change.

Exit gate: a short Project Profile (stack, structure, conventions, baseline result).

## 3. Feasibility analysis

**Purpose:** Find blockers while they are cheap.

Actions:
- Check platform and framework limits relevant to the feature (permissions, background execution, rate limits, quotas, store policies, browser support).
- Confirm every external API, SDK, or library capability against current documentation or the installed version.
- Identify technical risks: unknowns, third-party dependency, data migration, concurrency, security exposure.
- Decide go, adjust, or no-go, with reasons.

Exit gate: each risk has a mitigation or the user has been told it is unresolved.

## 4. Engineering strategy

**Purpose:** Pick an approach on purpose.

Actions:
- Generate two or three viable approaches, including the smallest one.
- Compare on correctness, complexity, risk, reversibility, performance, and maintenance cost.
- Choose one. Record the decision and the rejected alternative. Use `../templates/decision-record.md` for significant choices.

Exit gate: one chosen approach with a stated reason.

## 5. Architecture and logic design

**Purpose:** Decide structure and behavior before writing code. See `enginex-architecture` and `enginex-app-logic`.

Actions:
- Define component boundaries and dependency direction.
- Define the data model, ownership of state, and data flow.
- Define the error model: which errors exist, who handles each, what the user sees.
- Enumerate edge cases: empty, null, maximum size, duplicate, concurrent, partial failure, retry, offline, permission denied, clock and locale differences.
- For stateful flows, write the states and transitions explicitly.

Exit gate: edge-case list and state or data-flow description exist.

## 6. Implementation planning

**Purpose:** Turn the design into safe, ordered steps.

Actions:
- Split into steps that each compile and can be verified on their own.
- Order by risk: de-risk the unknown part early.
- For data or API changes, plan migration, compatibility, and rollback.
- Decide which tests prove each step.

Exit gate: ordered step list with a verification for each step.

## 7. Development

**Purpose:** Build it cleanly.

Actions:
- Implement step by step, keeping the project buildable.
- Follow existing conventions. Match surrounding style.
- Keep functions small and single-purpose. Name things by intent.
- Comment why, not what. Remove dead code you introduced.
- Do not touch unrelated code. If you find an unrelated bug, report it instead of fixing it silently.

Exit gate: all planned steps implemented, project builds.

## 8. Testing and validation

**Purpose:** Prove it works and keeps working. See `enginex-testing`.

Actions:
- Add or update tests that cover acceptance criteria, edge cases, and the bug (for fixes, a test that fails before and passes after).
- Run the full relevant test suite, linters, type checks, and build.
- Exercise the real flow manually or with a script when tests cannot cover it.
- Record exactly what was run and what happened.

Exit gate: results recorded using the honesty scale. Failures are fixed or reported, never hidden.

## 9. Performance and security audit

**Purpose:** Catch what functional tests miss. See `enginex-performance` and `enginex-security`.

Actions:
- Apply the security checklist to everything the change touches: inputs, authentication, authorization, storage, network, logging, dependencies.
- Apply the performance checklist to hot paths, startup, rendering, I/O, memory, and background work.
- Measure before optimizing. Do not optimize without evidence.

Exit gate: no unaddressed high-severity finding. Accepted risks are written down.

## 10. Production readiness review

**Purpose:** Confirm it is safe to ship and operate. See `enginex-release-ops`.

Actions:
- Walk the definition of done (see `definition-of-done.md`).
- Confirm configuration, secrets handling, migrations, backward compatibility, and rollback.
- Confirm logging and error reporting give enough signal to debug in production without leaking sensitive data.
- Update docs, changelog, and release notes.
- Produce the final report.

Exit gate: definition of done satisfied or exceptions listed with owner and reason.
