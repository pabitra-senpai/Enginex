---
name: enginex-backend-data
description: Backend and data engineering - API design and integration, database schema design and query optimization, migrations, authentication and authorization design, caching, networking, data persistence and synchronization, offline-first architecture, file storage, background jobs, and input validation at service boundaries. Use when creating or changing any server, API, bot backend, database, local storage layer, sync logic, or third-party integration, on any stack.
---

# Enginex Backend and Data

Covers the data and service side of phases 5, 7, and 9. Data outlives code. Treat schema, API contracts, and stored formats as long-term commitments.

## Workflow

1. **Model the data.** Entities, relationships, ownership, lifecycle (create, update, archive, delete), retention, and who may read or write each. See [data-and-api](references/data-and-api.md).
2. **Choose storage by access pattern,** not by habit. What queries run, how often, at what size, with what consistency need?
3. **Define the API contract** before implementation: routes or operations, request and response shapes, error format, auth, pagination, rate limits, versioning.
4. **Validate at the boundary.** Every external input is checked for type, range, length, format, and authorization before use.
5. **Plan migrations and compatibility** for any change to stored data or public contracts.
6. **Design for failure:** timeouts, retries with backoff, idempotency, partial failure, and degraded modes.
7. **Instrument:** structured logs, metrics, and correlation ids so production behavior is explainable.

## Data modeling rules

- One source of truth per fact. Derived data is a cache with an invalidation rule.
- Use stable, opaque identifiers for entities. Do not use mutable business values (email, username) as primary keys.
- Enforce integrity in the database where possible: not-null, unique, foreign keys, check constraints. Application checks alone can race.
- Store timestamps in UTC with explicit zone handling at the edges. Store money as integer minor units or exact decimals.
- Model deletion deliberately: hard delete, soft delete (with filtered queries), or anonymize. Consider privacy requirements.
- Plan for growth: indexes for real query patterns, pagination everywhere lists can grow, retention for logs and event tables.
- Version stored documents and payloads so they can evolve.

## Queries and performance

- Index columns used in filters, joins, and sort orders of frequent queries. Verify with the database's query plan tooling rather than guessing.
- Avoid N+1 queries: fetch related data in a batch or join.
- Select only needed columns. Paginate with a stable order. Prefer keyset (cursor) pagination for large or changing datasets.
- Keep transactions short. Do not call external services inside a transaction.
- Beware of unbounded `IN` lists, unindexed `LIKE '%x%'` searches, and loading whole tables into memory.

## API design rules

- Resource-oriented, consistent naming, correct use of methods and status codes for HTTP APIs. Keep behavior of each operation predictable.
- Uniform error shape: machine-readable code, human-readable message, field-level details for validation, correlation id. Never leak stack traces or internals.
- Pagination, filtering, and sorting are consistent across list endpoints.
- Make unsafe-to-repeat operations idempotent with an idempotency key.
- Version the contract. Make additive changes non-breaking. Deprecate before removing, and keep old clients working during a stated window.
- Rate limit and set request size limits. Document them.
- Timeouts everywhere: server request timeouts and client call timeouts.

## Authentication and authorization

Design belongs here, deep hardening belongs to `enginex-security`.

- Authenticate every non-public request. Authorize every action against the resource, not just the route. Check ownership or role on the server.
- Prefer proven standards and libraries (OAuth 2.0 and OpenID Connect flows, platform sign-in, well-reviewed session handling). Never invent your own cryptography or token scheme.
- Short-lived access credentials, revocable refresh or session mechanisms, secure storage on the client.
- Principle of least privilege for service accounts, API keys, and database roles.
- Keep secrets in environment configuration or a secret manager, never in source or client bundles.

## Caching

- Cache only data that is expensive and tolerates staleness. Define TTL and invalidation up front.
- Key caches by everything that changes the result (user, locale, parameters). Never share a cache entry across users when the content is user-specific.
- Protect against stampedes (many concurrent misses): request coalescing or jittered expiry.
- A cache must never be the only copy of important data.
- HTTP caching: correct validators and cache-control directives for each response class.

## Synchronization and offline-first

- Local database is the app's working source; the network updates it. The UI reads from local state.
- Use a durable outbound queue for writes made offline (see `enginex-app-logic`).
- Sync incrementally using change tokens, updated-since cursors, or version numbers, not full reloads.
- Define a conflict policy per entity type and test it: last-write-wins, server-authoritative, field-level merge, or user resolution.
- Handle deletions explicitly (tombstones) so they propagate.
- Make sync resumable and idempotent. Show sync status to the user.

## Integrations with third parties

- Wrap each external service behind a small interface so failures and changes are contained.
- Read the current official docs for limits, auth, and error semantics. Do not assume.
- Handle rate limits (respect retry hints), timeouts, malformed responses, and partial outages. Never let one slow dependency stall everything.
- Verify incoming webhooks (signatures or secret tokens) and handle duplicate and out-of-order deliveries.
- Keep credentials per environment and rotate them.

## Common mistakes

- Missing indexes found only in production.
- No pagination until a list grows large.
- Authorization checked only in the client.
- Schema changes that break running instances during deploy.
- Returning internal error details to clients.
- Treating a cache as storage.
- Retrying non-idempotent writes.
- Storing secrets or personal data in logs.

## Exit gate

Data model, contracts, validation, failure behavior, migration plan, and observability are defined. Continue with `enginex-security` for hardening and `enginex-testing` for contract and integration tests.
