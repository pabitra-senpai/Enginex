# Threat Model and Audit Checklist

## Contents

1. Lightweight threat modeling
2. STRIDE prompts
3. Audit checklist
4. Mobile and client-side extras
5. Incident response basics

## 1. Lightweight threat modeling

For a feature or app, write five short lists:

1. **Assets:** what is valuable (accounts, personal data, money, content, availability, reputation, API quota).
2. **Actors:** legitimate users, other users, anonymous visitors, admins, malicious insiders, compromised third parties, automated abusers.
3. **Entry points:** forms, APIs, webhooks, files, deep links, push messages, clipboard, intents, extensions' message channels, admin panels.
4. **Trust boundaries:** where data crosses from less trusted to more trusted (client to server, third party to your service, user file to parser).
5. **Top abuse cases:** the three to five most damaging things an attacker could try, and the control that stops each.

## 2. STRIDE prompts

| Threat | Ask |
|---|---|
| Spoofing | Can someone pretend to be another user or service? How is identity proven each time? |
| Tampering | Can data be changed in transit, in storage, or by the client? What detects it? |
| Repudiation | Can an actor deny an action? Is there an audit trail for sensitive operations? |
| Information disclosure | What can leak through errors, logs, caches, URLs, backups, or other users' requests? |
| Denial of service | What can be made expensive or unbounded by an attacker? Where are the limits? |
| Elevation of privilege | Can a low-privilege actor reach admin or other users' data? |

## 3. Audit checklist

**Input**
- [ ] Every entry point validates type, length, range, and format on the trusted side.
- [ ] No string-built queries, commands, or paths with untrusted data.
- [ ] Output encoded for context. No unsafe raw HTML rendering of user content.
- [ ] Uploads constrained and stored safely.

**Access control**
- [ ] Authentication required where intended. Default deny.
- [ ] Each resource access checks ownership or role server-side.
- [ ] Admin and internal routes are separately protected.
- [ ] Tokens expire, rotate, and are revoked on logout or credential change.

**Secrets and config**
- [ ] No secrets in repository, client bundle, logs, or error output.
- [ ] Environment-specific configuration. Safe defaults. Debug features off in production.
- [ ] `.gitignore` covers env files, keys, and local credentials.

**Transport and storage**
- [ ] TLS used for all network traffic and certificates verified.
- [ ] Sensitive local data stored in platform secure storage.
- [ ] Backups and exports handled with the same care as the primary data.

**Logging and errors**
- [ ] No personal data, credentials, or tokens in logs.
- [ ] Errors shown to users contain no internals.
- [ ] Security-relevant events are logged (login failure, permission denied, admin actions).

**Resilience**
- [ ] Rate limits and size limits on public endpoints and costly operations.
- [ ] Timeouts on all outbound calls.
- [ ] Webhook and callback authenticity verified. Duplicates tolerated.

**Dependencies**
- [ ] Lockfile committed. Audit tool run. No known critical vulnerabilities left unaddressed.
- [ ] New dependencies justified.

## 4. Mobile and client-side extras

- Assume the client is fully controllable by the user. Never trust client-side checks, flags, prices, or entitlements without server verification.
- Do not embed API secrets or private keys in the app, bundle, or extension. Use a backend to hold them and issue scoped, short-lived credentials.
- Request the fewest permissions. Declare and justify each. Handle denial.
- Protect exported components, deep links, and intents or URL schemes: validate the data they receive and the caller where possible.
- For web content shown in a webview or similar, restrict navigation to trusted origins and disable features not needed.
- For browser extensions, request minimal host permissions, avoid inline or remote code, and sanitize any page data before use.
- Use certificate pinning only with a rotation plan, since mistakes can lock users out.

## 5. Incident response basics

1. **Contain:** revoke exposed credentials, disable the affected feature or route, block the abuser.
2. **Assess:** what data, which users, what time window. Preserve logs.
3. **Fix:** patch the root cause. Add a regression test.
4. **Notify:** inform affected users and authorities where required by law or policy.
5. **Learn:** write a short post-incident note: cause, timeline, impact, prevention.
