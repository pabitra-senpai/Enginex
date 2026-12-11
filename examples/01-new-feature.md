# Example 1: Add "retry failed downloads" to an existing app

**Request:** "Add a retry button for failed downloads in my app."
**Task type:** Standard feature in an existing project.
**Skills loaded:** `enginex`, `enginex-discovery`, `enginex-app-logic`, `enginex-frontend-ux`, `enginex-testing`, plus the platform skill for the project.

## Phase 1 - Requirement analysis

- Goal: a user can retry a download that failed without re-adding it.
- Acceptance criteria:
  - Given a failed item, when the user taps Retry, then the download restarts and the item shows progress.
  - Given a non-retryable failure (for example file removed at the source), then Retry is not offered and the reason is shown.
  - Given repeated taps, then only one retry runs.
- Non-goals: automatic retry, bulk retry.
- Assumption (stated to the user): retry reuses the original URL and destination.

## Phase 2 - Inspection

Project Profile findings: downloads are modeled as a state per item (Queued, Running, Failed, Done). A repository owns persistence. The UI observes one state object per screen. Tests exist for the repository. Baseline build and tests pass.
Similar feature to mirror: the existing Cancel action, which sends an event to the same handler.

## Phases 3-6 - Feasibility, strategy, design, plan

- Feasible with the existing structure. No new dependency.
- Options: (a) add a Retry event to the existing state machine, (b) create a new retry service. Chose (a): smallest change that fits the current design.
- Design: new transition `Failed + Retry -> Queued` with a `retryable` flag set when the failure was transient. Duplicate Retry while Queued or Running is ignored.
- Edge cases listed: double tap, retry while offline, retry after app restart, failure that is permanent.
- Plan: 1) state transition and flag, 2) repository support, 3) UI button and states, 4) tests.

## Phase 7 - Development

Four small steps, build green after each. No unrelated edits.

## Phase 8 - Testing

- Unit tests for every transition involving Retry, including the ignored duplicate.
- Repository test for persisted state after restart.
- Manual script for the UI flow with airplane mode on and off.
- Executed: unit and repository tests (Verified). UI flow traced through code but not run on a device (Reasoned).

## Phases 9-10 - Audit and readiness

- Security: no new input surface. Performance: no new work on the main thread.
- Docs: changelog entry added.

## Final report (abridged)

- What changed: Retry transition, repository support, button with progress state, tests.
- Why: extends the existing state machine rather than adding a parallel mechanism.
- Verification: unit and repository tests Verified. UI on device Reasoned.
- Risks: none known. Follow-up suggestion: automatic retry with backoff, left out per non-goals.
