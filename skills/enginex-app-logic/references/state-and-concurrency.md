# State Machines and Concurrency Patterns

## Contents

1. Designing a state machine
2. Example: upload flow
3. Concurrency hazards and fixes
4. Retry and backoff
5. Idempotency
6. Offline queue pattern

## 1. Designing a state machine

1. List states as nouns or conditions (Idle, Uploading, Paused, Failed, Done).
2. List events (Start, Progress, Pause, Resume, Error, Cancel, Complete).
3. Fill a table: for each state and event, give the next state and the side effect, or mark it "invalid" and decide whether to ignore or reject.
4. Mark terminal states. Decide how a terminal state is reset.
5. Implement as one function: `next(state, event) -> (state, effects)`. Keep effects (I/O) outside the function.
6. Test the table directly. Every invalid cell needs a test or an explicit decision.

Benefits: no impossible state combinations, easy logging of transitions, easy testing.

## 2. Example: upload flow

| State | Start | Progress | Pause | Resume | Error | Cancel | Complete |
|---|---|---|---|---|---|---|---|
| Idle | Uploading | invalid | invalid | invalid | invalid | Idle | invalid |
| Uploading | ignore | Uploading | Paused | ignore | Failed | Cancelled | Done |
| Paused | ignore | ignore | ignore | Uploading | Failed | Cancelled | invalid |
| Failed | Uploading (retry) | invalid | invalid | invalid | ignore | Cancelled | invalid |
| Done, Cancelled | terminal | | | | | | |

Notes: "ignore" means a harmless duplicate, so do nothing. "invalid" means a bug elsewhere, so log it.

## 3. Concurrency hazards and fixes

| Hazard | Symptom | Fix |
|---|---|---|
| Lost update | Two writers overwrite each other | Versioned writes, compare-and-set, serialize through one owner |
| Stale response | Older request finishes after newer one and overwrites UI | Cancel previous, or tag requests and drop outdated results |
| Double submit | Duplicate records or charges | Disable control while pending and enforce idempotency server-side |
| Check-then-act | Condition true at check, false at act | Make the check and act atomic (transaction, lock, unique constraint) |
| Deadlock | Everything hangs | Consistent lock ordering, avoid nested locks, use timeouts |
| Shared mutable collection | Rare crashes or corrupt data | Immutable snapshots, thread confinement, or a single guarded owner |
| Leaked work | Background task outlives its screen | Tie to a lifecycle scope and cancel on exit |
| Thundering herd | Many clients retry together | Jittered backoff, request coalescing |

## 4. Retry and backoff

- Retry only when the failure is likely transient (timeouts, connection reset, 429, 5xx) and the operation is idempotent.
- Do not retry validation errors, authorization errors, or 4xx other than 408 and 429.
- Delay formula: `delay = min(cap, base * 2^attempt)` then randomize (full jitter: random between 0 and delay).
- Limit both attempts and total elapsed time. Surface the failure to the user after the limit.
- Honor any server-provided wait hint.

## 5. Idempotency

An operation is idempotent when doing it twice has the same effect as once.

- Natural idempotency: set a value, delete by id, upsert by unique key.
- Made idempotent: client generates a unique key per logical operation, server stores the key with the result, and a repeat returns the stored result.
- Keep idempotency records long enough to cover the longest realistic retry window.
- Consumers of at-least-once messages dedupe by message id or business key.

## 6. Offline queue pattern

For actions taken without connectivity:

1. Write the action to a durable local queue with a unique id, timestamp, and payload version.
2. Apply the change locally (optimistic update) and mark it pending in the UI.
3. A single sender drains the queue in order when connectivity returns. Use idempotency keys.
4. On permanent failure, mark the item failed, keep it visible, and let the user retry or discard.
5. On conflict, apply a defined policy (server wins, client wins, field merge, or ask the user). Decide per data type, not globally.
6. Survive restarts: the queue is persisted and processed again on launch.
