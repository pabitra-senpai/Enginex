# Testing Strategy and Patterns

## Contents

1. Picking the test level
2. Risk-based planning
3. Patterns by area
4. Test data
5. Manual test script template
6. Regression suite hygiene

## 1. Picking the test level

Ask: what is the smallest test that would fail if this broke?

| If the failure is in | Use |
|---|---|
| A calculation, rule, parser, or state transition | Unit test |
| A query, repository, or serialization against real storage | Integration test with a real or in-memory database |
| An HTTP handler's validation, auth, and response shape | Integration test through the handler |
| Agreement between two services or app and server | Contract test, or shared schema validation |
| A multi-screen user journey | End-to-end or UI test for the most important journeys only |
| Layout, feel, gestures, device quirks | Manual test on real devices |
| Visual regressions in components | Screenshot comparison, if the project already uses it |

## 2. Risk-based planning

Score each area by impact and likelihood of failure. Test heavily where both are high.

High-risk areas by default: authentication and authorization, payments and money math, data migration, sync and conflict logic, file handling, parsing untrusted input, background jobs, anything that deletes data.

## 3. Patterns by area

**Pure logic:** table-driven tests with many input and expected pairs. Add property-style checks where available (for any input, decode(encode(x)) equals x, sorting is idempotent, totals are non-negative).

**State machines:** test every cell of the transition table, including invalid transitions.

**Async code:** use the framework's test scheduler or controllable clock. Assert on final state and on intermediate states where order matters. Test cancellation and timeout paths.

**Database code:** run migrations in tests from scratch and from the previous version. Test constraints (unique, not null) by asserting violations are handled.

**HTTP APIs:** test success, validation failure, unauthenticated, unauthorized (another user's resource), not found, conflict, rate limit, and oversized payload.

**Bots and webhooks:** feed recorded sample payloads for each update type. Test duplicate delivery, malformed payloads, and unauthorized senders.

**UI components:** test behavior by role and visible text as the user perceives it. Cover loading, empty, error, and content states.

**Extensions:** test message handlers and storage logic as units. Test the manifest permissions list for minimality in review.

## 4. Test data

- Build data with small factory functions that set sensible defaults and let each test override only what matters.
- Include awkward real-world data: long names, emoji and non-ASCII text, apostrophes, leading and trailing spaces, very large numbers, empty strings, time zone boundaries.
- Never use real personal data or production secrets in tests.
- Keep test data close to the test that uses it.

## 5. Manual test script template

Use when automation is impractical.

```
Test: <name>
Preconditions: <device, account, data state>
Steps:
  1. <action>
  2. <action>
Expected: <observable result>
Variations: <offline, denied permission, large text, dark mode>
Result: PASS | FAIL | NOT RUN   Notes:
```

## 6. Regression suite hygiene

- Every fixed bug gets a permanent test.
- Delete tests that duplicate coverage and slow the suite without protecting anything.
- Keep the suite fast. Split slow tests into a separate stage that still runs before release.
- When a test fails, fix the code or the test deliberately. Never edit an assertion just to turn it green without understanding why it failed.
