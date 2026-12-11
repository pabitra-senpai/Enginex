# Data and API Reference

## Contents

1. Choosing storage
2. Migration playbook
3. Expand and contract pattern
4. API error format
5. Pagination
6. Webhook handling
7. Observability basics

## 1. Choosing storage

| Need | Typical fit |
|---|---|
| Relational data, integrity, ad hoc queries, transactions | Relational database (PostgreSQL, SQLite, MySQL) |
| Embedded local storage on a device or small tool | SQLite or the platform's database layer |
| Simple key-value settings | Platform preferences store |
| Flexible documents with simple access patterns | Document database, with discipline on schema versions |
| Fast ephemeral data, counters, rate limits, queues | In-memory store such as Redis |
| Large binary files | Object storage, with metadata in the database |
| Full-text search at scale | Dedicated search engine, or database full-text features at small scale |

Default to a relational database unless a clear access pattern argues otherwise. Check the hosting provider's current free-tier and persistence guarantees before relying on them. Some free tiers use ephemeral disks or sleep after inactivity, which breaks local-file storage and long-running state.

## 2. Migration playbook

1. Write the migration as a versioned, ordered, reviewable script. Never edit an applied migration.
2. Make it safe to run once and fail cleanly (transactional where the database supports it).
3. Test on a copy of realistic data, including empty and large cases.
4. Back up before applying to production.
5. Decide rollback: a down migration, a restore, or a forward fix. Say which.
6. Deploy order matters: code must work with both the old and new schema during the rollout.

## 3. Expand and contract pattern

For breaking changes without downtime:

1. **Expand:** add the new column, table, or field alongside the old. Keep the old working.
2. **Dual write or backfill:** write both, backfill historical data in batches.
3. **Migrate readers:** switch reads to the new structure and verify.
4. **Contract:** after all clients have moved, remove the old structure.

Apply the same pattern to API fields, stored file formats, and local database schemas in shipped apps, where old app versions will exist in the wild for a long time.

## 4. API error format

Use one shape everywhere:

```json
{
  "error": {
    "code": "validation_failed",
    "message": "Some fields are invalid.",
    "details": [{ "field": "email", "issue": "must be a valid address" }],
    "requestId": "a1b2c3"
  }
}
```

- `code` is stable and machine-readable. `message` is safe to show.
- Use correct status classes: 400 for malformed or invalid input, 401 for unauthenticated, 403 for forbidden, 404 for missing, 409 for conflicts, 429 for rate limiting, 5xx for server faults.
- Never include stack traces, SQL, file paths, or secrets.

## 5. Pagination

| Style | Use when | Notes |
|---|---|---|
| Offset and limit | Small, stable datasets, simple admin tables | Slow and inconsistent on large or changing data |
| Keyset (cursor) | Feeds and large lists | Requires a unique, stable sort key. Return an opaque next cursor |

Always cap the page size on the server. Always define the sort order and its tie-breaker.

## 6. Webhook handling

1. Verify authenticity (signature or shared secret header) before parsing.
2. Respond quickly with success, then process asynchronously if work is slow.
3. Deduplicate by event id. Expect retries and out-of-order delivery.
4. Log the event id and outcome. Keep failed events for replay.
5. Do not trust payload data blindly. Re-fetch from the source of truth if the decision is sensitive.

## 7. Observability basics

- **Logs:** structured (key-value or JSON), with level, timestamp, request or correlation id, and the operation name. No secrets, tokens, or unnecessary personal data.
- **Metrics:** request rate, error rate, latency percentiles, queue depth, job failures.
- **Health checks:** a cheap endpoint that checks the process, and a deeper one that checks critical dependencies.
- **Alerts:** on symptoms users feel (error rate, latency), not every internal blip.
