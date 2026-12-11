---
name: enginex-testing
description: Testing and quality engineering for any stack - test strategy, unit, integration, end-to-end and UI tests, regression tests, edge-case and property testing, mocking and test architecture, test data, flaky test handling, static analysis, linting, type checking, and quality gates. Use when adding or changing behavior, fixing a bug, refactoring, preparing a release, or when the project has weak or no tests and a change must still be verified.
---

# Enginex Testing and Quality

Covers lifecycle phase 8. A change is not done until its behavior is proven by something that ran, and its failure would be noticed by something that will run again.

## Workflow

1. **Derive tests from the spec,** not from the implementation. Each acceptance criterion and each edge case from the design maps to at least one check.
2. **Choose the cheapest level that can catch the failure.** See [strategy-and-patterns](references/strategy-and-patterns.md).
3. **For a bug fix:** first write a test that reproduces the bug and fails. Then fix. Then watch it pass. This proves the test is real.
4. **Run everything relevant:** new tests, existing tests, linters, type checks, build.
5. **Report honestly** with the Verified, Reasoned, Unverified scale. If tests could not be run, say why and give the exact commands for the user.

## Test pyramid in practice

| Level | Purpose | Speed | Share |
|---|---|---|---|
| Static checks (types, lint, format) | Catch whole classes of mistakes for free | Instant | Always on |
| Unit | Rules, algorithms, state transitions, pure logic | Milliseconds | Many |
| Integration | Real collaboration: database, repository with storage, API handler with validation | Seconds | Some |
| Contract | Agreement between client and server or between modules | Seconds | Where boundaries exist |
| End-to-end and UI | Critical user journeys on the real stack | Slow | Few, high-value |
| Manual exploratory | Feel, layout, device quirks | Human time | Before release |

Invest where risk is highest: money, data loss, security, core flows, and complex logic.

## What a good test looks like

- **Name states behavior:** `rejects_expired_token`, not `test1`.
- **Arrange, act, assert** with one clear reason to fail.
- **Deterministic:** no dependency on wall-clock time, random values, network, ordering, or shared state. Inject clocks, random sources, and IDs.
- **Independent:** runs alone and in any order.
- **Fast enough** to run on every change.
- **Asserts outcomes,** not private implementation details, so refactoring does not break it.
- **Fails clearly** with a message that points to the cause.

## Edge-case coverage

For each feature test at least: empty input, single item, boundary values (min, max, just outside), invalid and malformed input, duplicates, failure of each dependency (timeout, error, bad data), permission denied, repeated call, and cancellation. Add concurrency and ordering cases where the design has them. Add unauthorized-access cases for every protected operation.

## Mocking rules

- Prefer real collaborators or lightweight fakes (in-memory database, fake clock, fake server) over mocks that script exact calls.
- Mock at architectural boundaries (network, clock, filesystem, third-party services), not inside your own domain logic.
- Do not mock what you are testing.
- A test that only verifies mocks were called proves little. Assert on results and state.
- Keep fakes honest by running them against the same contract tests as the real implementation where possible.

## Testing with weak or no tests

When the project has little coverage:

1. Add **characterization tests** around the code you will touch to pin current behavior.
2. Make the change.
3. Verify the characterization tests still pass, plus new tests for new behavior.
4. If automated tests are impractical, write a precise manual test script (steps, expected results) and run it, or give it to the user.

## Flaky tests

- Never ignore or blanket-retry a flaky test. Find the cause: shared state, timing, ordering, network, real time, or randomness.
- Replace sleeps with explicit waits on conditions or events.
- Quarantine only with a tracked reason and owner, and a fix date.

## Static analysis and quality gates

- Run the project's linter, formatter, and type checker. Do not disable rules to pass. Fix the cause or document a narrow, justified exception.
- Treat compiler and framework warnings as signals. Do not add new ones.
- Gate merges and releases on: build success, tests passing, lint and type checks clean, no new high-severity vulnerabilities.
- Track coverage as a smell detector, not a goal. Uncovered critical logic matters more than a percentage.

## Common mistakes

- Writing tests after the fact that mirror the implementation and pass trivially.
- Marking a test skipped to get a green build.
- Testing only the happy path.
- Over-mocking so that tests pass while the real integration is broken.
- Sharing mutable fixtures across tests.
- Claiming "all tests pass" without running them.

## Exit gate

Acceptance criteria and edge cases mapped to executed checks, bug fixes have a failing-then-passing test, gates are green or exceptions are reported.
