---
name: enginex-platform-bots
description: Chat bot engineering, especially Telegram bots with frameworks such as aiogram, python-telegram-bot, grammY, Telegraf, and node-telegram-bot-api. Covers webhook versus long polling, update handling, conversation state, inline keyboards and callbacks, rate limits, file handling, admin features, persistence, deployment on hosts like Render, and bot security. Use for any bot that receives user messages and commands, including Telegram-to-storage bots, media bots, and bot-plus-dashboard systems.
---

# Enginex Platform: Chat Bots (Telegram focus)

Platform-specific layer. Limits and API behavior are version- and policy-dependent. Confirm numbers below against the current official Bot API documentation before depending on them. Other chat platforms follow the same architecture with different limits.

## First, inspect

- Language and framework, transport (webhook or polling), where state is stored, how updates are routed, how the bot is deployed, and how secrets are loaded.
- Handler organization, middleware, error handling, and how admin or owner permissions are determined.

## Transport

| | Long polling | Webhook |
|---|---|---|
| Setup | Simple, works behind NAT, good for local development | Needs a public HTTPS endpoint |
| Latency and efficiency | Constant outbound requests | Push, efficient, suits serverless and web hosts |
| Constraint | Only one consumer per bot token | Telegram stops using polling while a webhook is set |

- Never run two instances against the same token using polling (conflict errors and lost updates). Remove the webhook before switching to polling, and the reverse.
- For webhooks, set a secret token when registering the webhook and verify it on every incoming request. Reject anything else. Respond quickly with success and process slow work asynchronously, because slow responses cause retries and duplicate deliveries.
- Hosts that sleep or restart (some free tiers) delay or drop work. Make processing resumable and keep durable state outside the instance.

## Update handling design

- Parse defensively. An update can contain many types (message, edited message, callback query, channel post, member updates, inline queries). Handle the ones you support and ignore the rest safely.
- Deduplicate by update id when processing is not idempotent.
- Route by command and by conversation state. Keep handlers thin and move logic to services that do not import the bot framework, so they can be tested.
- Every handler is wrapped in error handling that logs the cause and sends the user a short friendly failure message. One bad update must never crash the process.

## Conversation state

- Use an explicit state machine per user or chat (see `enginex-app-logic`). Persist it if the bot restarts or runs multiple instances.
- Provide a cancel path from every multi-step flow. Expire stale states.
- Scope state by chat and user. Group chats need care: many users share one chat.

## Keyboards, callbacks, and messages

- Inline keyboard callback data has a small size limit, so store identifiers rather than full payloads, and keep a server-side lookup. Always answer callback queries so the client stops showing a loading state.
- Callback data comes from the client and can be forged. Authorize the action on the server, never trust that "only the right user could press it".
- Messages have a length limit, and captions have a shorter one. Split long text, or send as a file. Escape text correctly for the parse mode in use, because unescaped special characters cause send failures and can be abused to inject formatting.
- Edit messages instead of sending new ones for progress and pagination to reduce spam.

## Rate limits and reliability

- The platform enforces limits per chat and for bulk sends. Queue outgoing messages, throttle, and handle rate limit responses by waiting the indicated retry time.
- Broadcasting to many users needs a queue, pacing, and removal of users who blocked the bot.
- Handle common failures: bot blocked by user, chat not found, message not modified, message too old to edit, forbidden in group.
- Use timeouts and retries with backoff for API calls.

## Files and media

- The standard cloud Bot API has size limits for downloads and uploads that are smaller than what users can send in the apps. Confirm the current numbers. A self-hosted Bot API server raises these limits.
- Prefer sending by existing file identifier when re-sending known files.
- Stream large transfers instead of loading them fully into memory. Clean up temporary files.
- Validate file types and sizes before processing. Never execute or trust uploaded content.
- If the bot relays files to another storage service, handle that service's auth refresh, quotas, and resumable uploads.

## Admin features and security

- Define the owner and admin identities by stable numeric user id from configuration, never by username.
- Gate every admin command and admin callback with a server-side check.
- Rate limit per user. Add flood protection and, where useful, simple anti-abuse rules.
- Keep the bot token and all service credentials in environment configuration. Never log the token or full updates containing private data. If the token leaks, revoke it through the platform's bot management immediately and redeploy.
- Respect privacy: store only what the feature needs, and provide a way to delete a user's data.
- Do not collect or process user data beyond the stated purpose.

## Persistence

- Choose a real database for anything that must survive restarts. Local files on ephemeral hosts are lost on redeploy.
- Store telegram ids as integers (64-bit safe in the chosen database and language).
- Index lookups used on every update (user id, chat id).
- Plan data migrations like any production service (see `enginex-backend-data`).

## Testing bots

- Unit test services and state transitions without the network.
- Replay recorded update payloads through the router for each supported update type.
- Test duplicate delivery, malformed payloads, blocked-user errors, and long-running handlers.
- Use a separate test bot token and test chats. Never test against production users.

## Bot-specific mistakes

- Two instances polling the same token.
- Blocking the event loop with synchronous file or network work in an async framework.
- Holding conversation state only in memory on a host that restarts.
- Trusting callback data or usernames for authorization.
- Ignoring rate limits and getting throttled during broadcasts.
- Logging tokens or private message content.
- Sending unescaped user text in a formatted parse mode.
