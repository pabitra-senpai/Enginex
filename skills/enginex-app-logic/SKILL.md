---
name: enginex-app-logic
description: Application logic engineering - business rules, state management, data flow, state machines, algorithms and data structures, asynchronous programming, concurrency and race conditions, event-driven design, transactions and data consistency, idempotency, retries, and error handling with edge cases. Use when implementing or reviewing any non-trivial behavior, multi-step workflows, background jobs, queues, caches with invalidation, offline queues, or anything where "it works on the happy path" is not enough.
---

# Enginex Application Logic

Covers lifecycle phase 5 (logic design) and the logic part of phase 7. Most production bugs are logic bugs in states and timing the developer never wrote down.

## Workflow

1. **Name the rules.** Write each business rule as a plain sentence with its inputs and outputs. If you cannot state it, you cannot implement it.
2. **Model the state.** List every state the thing can be in and every event that moves it. Use a state machine for any flow with more than two modes. See [state-and-concurrency](references/state-and-concurrency.md).
3. **Choose data structures by the access pattern.** What is looked up, how often, in what order, at what size?
4. **Define the error model.** See below.
5. **Enumerate edge cases.** Use the checklist below before writing code.
6. **Implement as pure logic where possible.** Pure functions (input to output, no I/O) are easy to test and reason about. Push I/O to the edges.
7. **Prove it.** Test the rules directly, including every edge case. See `enginex-testing`.

## Edge-case checklist

Run every feature through this list and write down which items apply:

- **Data:** empty, null or missing, single item, maximum size, duplicate, malformed, wrong type, unexpected encoding, very long string, special characters, negative or zero numbers, overflow.
- **Time:** time zones, daylight saving, clock changes, locale formats, expired or future timestamps, ordering ties.
- **Sequence:** repeated action (double tap, double submit), out-of-order events, action during loading, action after cancellation.
- **Concurrency:** two actors changing the same data, stale reads, partial updates.
- **Environment:** offline, slow network, interrupted request, low memory, low storage, background or killed process, permission denied or revoked.
- **Lifecycle:** first run, upgrade from an older data format, logout or account switch, app restart mid-operation.
- **Scale:** ten items versus ten million.
- **Hostile input:** see `enginex-security`.

## Error model

Decide up front and apply consistently:

- **Classify errors.** Expected and recoverable (validation, not found, conflict, offline) versus unexpected (bugs, corruption). Model the expected ones as typed results or explicit error kinds, not as generic exceptions with string messages.
- **Handle at the right layer.** The layer that can act on the error handles it. Lower layers translate and propagate with context. Never swallow an error silently.
- **User message versus log message.** Users get a short plain-language action. Logs get the technical cause and context (without sensitive data).
- **Retry policy.** Retry only transient failures and only idempotent operations. Use exponential backoff with jitter and a cap on attempts and total time. Respect server hints such as retry-after.
- **Fail safe.** On uncertainty about authorization or data integrity, deny or stop rather than continue.
- **Cleanup.** Release resources, cancel work, and restore consistent state in every exit path.

## Async and concurrency rules

- Pick one concurrency model per layer and use it consistently (structured concurrency, promises with async/await, coroutines, threads with queues).
- Every async operation has an owner, a timeout, and a cancellation path tied to the lifetime of whatever started it.
- Never block the UI or request-critical thread with I/O or heavy computation.
- Shared mutable state is the enemy. Prefer immutable data, message passing, or confining state to one thread or actor. If shared state is unavoidable, protect it with one clear mechanism and keep critical sections tiny.
- Guard against races from rapid repeated triggers: debounce, cancel the previous request, ignore stale responses by checking a request id or version.
- Make operations **idempotent** when they can be retried or delivered twice: use idempotency keys or natural unique keys.

## Data consistency

- Define the source of truth for every piece of data. Everything else is a cache with an invalidation rule.
- Group steps that must succeed or fail together in a transaction. If a transaction is not possible (across services), design compensation or reconciliation.
- Validate invariants at the boundary where data enters the domain and enforce them again at storage where cheap (constraints, unique indexes).
- For optimistic concurrency, carry a version or timestamp and reject stale writes with a clear conflict result.
- Never derive truth from the UI state.

## State management rules

- One owner per piece of state. Others observe or request changes.
- Represent UI state as a single immutable snapshot per screen when possible, including loading, content, empty, and error as explicit variants. This makes impossible states unrepresentable.
- Separate ephemeral UI state (scroll position, text field focus) from durable app state (data, settings).
- Persist only what must survive restarts. Version persisted formats and migrate them.

## Algorithms and data structures

- Choose by measured or reasoned complexity at the real data size. A simple linear scan over fifty items beats a clever structure.
- Use the standard library first.
- State the complexity of anything inside a loop over user data. Watch for accidental quadratic behavior (nested searches, repeated string concatenation, list-contains in a loop).
- Paginate or stream large datasets instead of loading everything.
- Sort, deduplicate, and search with stable, deterministic keys. Define tie-breaking.

## Event-driven design

- Events describe facts that happened (past tense), carry enough data to be handled without extra lookups, and are versioned.
- Handlers are idempotent and tolerate duplicates and reordering.
- Define delivery guarantees honestly (at-most-once, at-least-once) and design for them.
- Keep a dead-letter path or failure log for events that cannot be processed.
- Avoid hidden event chains that make flow impossible to follow. Document who emits and who consumes.

## Common mistakes

- Boolean flag explosions instead of an explicit state type.
- Fixing a race with a delay.
- Retrying non-idempotent operations and creating duplicates.
- Catching broad exceptions and continuing.
- Trusting the order or uniqueness of async responses.
- Storing derived values that go stale.
- Using floating point for money. Use integer minor units or decimal types.
- Using local device time where server or UTC time is required.

## Exit gate

Rules, states, edge cases, and error handling are written down and mapped to tests. Then implement, and continue with `enginex-testing`.
