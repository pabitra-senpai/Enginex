# Definition of Done

A change is done only when every applicable item is satisfied or listed as an exception with a reason.

## Correctness
- [ ] Every acceptance criterion is demonstrably met.
- [ ] Edge cases from the design phase are handled: empty, null, large, duplicate, concurrent, offline, denied, partial failure.
- [ ] Errors are handled at the right layer and shown to the user in plain language.
- [ ] No placeholder logic, fake data, or leftover debug code.

## Integration
- [ ] Existing features still work (regression checked).
- [ ] The project builds from a clean state with the documented commands.
- [ ] Existing tests pass. New tests exist for new behavior and for fixed bugs.
- [ ] Linting, formatting, and type checks pass.

## Security and privacy
- [ ] All external input is validated.
- [ ] Authorization is enforced on the server or trusted side, not only in the UI.
- [ ] No secrets in source, logs, or client bundles.
- [ ] Sensitive data is stored and transmitted safely and collected only when needed.

## Performance
- [ ] No unbounded loops, queries, lists, or memory growth.
- [ ] No blocking work on the UI or request-critical thread.
- [ ] Hot paths measured if the change touches them.

## Operations
- [ ] Configuration is documented and has safe defaults.
- [ ] Migrations are forward-safe and have a rollback or recovery plan.
- [ ] Logs and errors give enough context to diagnose, without sensitive data.
- [ ] Backward compatibility for stored data, APIs, and settings is preserved or the break is documented.

## Documentation and delivery
- [ ] README, setup, or usage docs updated where behavior changed.
- [ ] Changelog or release notes updated.
- [ ] Final report written with the honesty scale: Verified, Reasoned, Unverified.
