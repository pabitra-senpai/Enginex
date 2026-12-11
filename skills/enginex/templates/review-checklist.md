# Change Review Checklist

## Scope
- [ ] The change does what was asked and nothing unrelated.
- [ ] Existing architecture and conventions are respected.
- [ ] No unnecessary new dependencies, abstractions, or reformatting.

## Correctness
- [ ] Acceptance criteria met. Edge cases handled.
- [ ] Errors handled at the right layer with clear user messages.
- [ ] Concurrency, retries, and idempotency considered where relevant.

## Security and privacy
- [ ] Inputs validated on the trusted side. Authorization enforced server-side.
- [ ] No secrets or sensitive data in code, logs, or bundles.

## Performance
- [ ] No unbounded work, memory, or queries. Hot paths measured if touched.

## Quality
- [ ] Tests added or updated, and executed. Bug fixes have a regression test.
- [ ] Lint, type check, and build pass.
- [ ] Docs and changelog updated.

## Operations
- [ ] Migration and compatibility handled. Rollback plan stated.
- [ ] Logging gives enough signal without leaking data.

## Report
- [ ] Verification labeled Verified, Reasoned, or Unverified.
