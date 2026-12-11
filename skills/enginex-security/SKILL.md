---
name: enginex-security
description: Security, privacy, and reliability engineering for any application - threat modeling, secure coding, input validation, authentication and authorization review, secrets management, secure storage and transport, dependency risk, privacy by design, logging hygiene, defensive programming, and failure recovery. Use whenever code handles user input, credentials, tokens, personal data, files, payments, network requests, webhooks, permissions, or admin functions, and during every pre-release audit.
---

# Enginex Security and Reliability

Covers lifecycle phase 9 (security audit) and the secure-by-default habits of phase 7. Security is a property of the design, so apply it early and re-check before release.

## Workflow

1. **Model threats** for the change. See [threat-model-and-checklist](references/threat-model-and-checklist.md). Ask: what are the assets, who are the actors (including malicious users and compromised dependencies), what are the entry points, what is the worst outcome?
2. **Apply the secure coding rules** below while implementing.
3. **Run the audit checklist** in the reference on everything the change touches.
4. **Fix or document** each finding. High-severity issues block release. Accepted risks are written down with a reason.
5. **Add tests** for the abuse cases (invalid input, unauthorized access, replay), not only for normal use.

## Secure coding rules

**Input and output**
- Treat all external data as hostile: user input, files, headers, URLs, webhook payloads, deep links, clipboard, inter-process messages, third-party API responses, and stored data written by other versions.
- Validate on the trusted side (server or app core) by allow-list: type, length, range, format. Client-side checks are convenience only.
- Use parameterized queries or safe query builders. Never build queries, shell commands, file paths, or HTML by concatenating untrusted strings.
- Encode output for its context (HTML, attribute, URL, JavaScript, SQL, shell). Prefer framework auto-escaping. Avoid raw HTML injection APIs, and if unavoidable, sanitize with a maintained library.
- Validate file uploads: size, type by content (not just extension), generated storage names, no execution, stored outside the web root or in object storage.
- Prevent path traversal: resolve and verify paths stay inside the allowed directory.
- Guard against server-side request forgery when fetching user-supplied URLs: allow-list hosts, block internal address ranges, limit redirects and response size.

**Authentication and authorization**
- Authorize every request on the server, against the specific resource, with a default of deny. Do not rely on hidden UI.
- Use established libraries and protocols. Hash passwords with a modern, slow, salted algorithm designed for passwords. Never store or log plain passwords.
- Protect against brute force: rate limits, lockouts or delays, and monitoring.
- Session and token handling: short lifetimes, rotation, revocation on logout and password change, secure flags on cookies, no tokens in URLs.
- For sensitive actions require re-authentication or confirmation.
- Verify the identity of webhook senders and callback sources (signature or secret token). Compare secrets with constant-time comparison.

**Secrets**
- No secrets in source control, client bundles, logs, error messages, analytics, or screenshots. Use environment variables or a secret manager per environment.
- Separate keys per environment. Use least-privilege scopes. Provide rotation steps.
- If a secret may have been exposed, treat it as compromised: revoke and rotate. Removing it from history is not enough.
- Never ask a user to paste a secret into chat or a command line that is stored in history. Prefer interactive prompts, credential helpers, or environment files that are git-ignored.
- Anything shipped to a client (web bundle, mobile app, extension) is public. Do not put real secrets there.

**Data protection and privacy**
- Collect the minimum data needed. Define retention and deletion.
- Encrypt in transit (TLS everywhere, verify certificates). Encrypt sensitive data at rest, using the platform's secure storage for credentials and keys.
- Do not log personal data, credentials, tokens, or full payloads. Mask identifiers where logs need them.
- Respect permission models: request permissions at the moment of need, explain why, and work gracefully when denied.
- Honor user rights where applicable: export, delete, and consent management. Check the legal requirements of the target audience and stores.
- Treat analytics and crash reporting as data collection. Disclose and minimize.

**Dependencies and supply chain**
- Add dependencies deliberately. Prefer well-maintained ones. Pin versions and commit lockfiles.
- Run the ecosystem's audit tooling. Update vulnerable packages promptly.
- Be cautious with install scripts, unmaintained packages, and typosquatted names.
- Do not execute or load remote code at runtime unless the platform explicitly allows it and the source is trusted and verified.

## Reliability and defensive programming

- Fail safe: when a security check cannot be completed, deny.
- Validate assumptions with assertions in development and graceful handling in production.
- Timeouts, circuit breakers, and bulkheads around unreliable dependencies.
- Back up data that matters and test restoring.
- Design recovery: crash-safe writes (write to temp, then atomically rename), resumable operations, migrations that can be re-run.
- Rate limit and size-limit anything an attacker can trigger repeatedly.
- Keep error messages informative for logs and minimal for users.
- Run with least privilege: minimal OS, cloud, and database permissions.

## Severity guide

| Severity | Examples | Action |
|---|---|---|
| Critical | Authentication bypass, remote code execution, secret exposure, mass data leak | Block release, fix immediately |
| High | Broken authorization on a resource, injection, stored XSS, insecure token storage | Block release |
| Medium | Missing rate limit, verbose errors, weak validation without clear exploit | Fix soon, document |
| Low | Hardening gaps, missing headers with low impact | Schedule |

## Common mistakes

- Trusting client-supplied user ids, prices, roles, or flags.
- Authorization only on list endpoints but not on item endpoints.
- Secrets committed "temporarily".
- Logging full request bodies.
- Disabling certificate checks to "make it work".
- Using a permissive cross-origin policy together with credentials.
- Rolling custom crypto or custom auth.
- Giving admin features the same trust as normal routes.

## Exit gate

Threats considered, checklist run, no unresolved high or critical finding, abuse-case tests exist.
