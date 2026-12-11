---
name: enginex-platform-extensions
description: Browser extension engineering for Chrome and Edge using Manifest V3, and notes for Firefox. Covers manifest design, minimal permissions, service worker lifecycle, content scripts, message passing, storage, network request observation, downloads, side panel and popup UI, security and privacy rules, store review readiness, and packaging. Use for any browser extension, including media detectors and downloaders, page tools, and productivity add-ons.
---

# Enginex Platform: Browser Extensions (Manifest V3)

Platform-specific layer. Extension APIs, permission rules, and store policies change. Confirm every API and permission against the current browser extension documentation and the target store policy before use.

## First, inspect

- `manifest.json`: `manifest_version`, permissions, host permissions, background definition, content scripts, action or side panel, web accessible resources, content security policy.
- Which contexts exist (service worker, content scripts, popup, options page, offscreen documents) and how they message each other.
- Which storage areas hold which data.

## Manifest design

- Request the minimum permissions. Prefer narrow host patterns over all-sites access. Use optional permissions requested at runtime for features that not every user needs.
- Every permission needs a plain-language justification for the store review and the privacy disclosure.
- Declare content script match patterns narrowly, and choose the run timing deliberately.
- Web accessible resources should be limited to what pages truly need.

## Service worker lifecycle (the most common source of bugs)

- The background service worker is event-driven and is stopped when idle. It does not stay running, and global variables do not persist.
- Register event listeners synchronously at the top level of the worker script, not inside async callbacks, or events will be missed after a restart.
- Persist any state that matters in extension storage. Treat in-memory variables as a cache that can vanish at any time.
- Do not use long-lived timers. Use the alarms API for scheduled work, and note its minimum interval rules in the current documentation.
- Long tasks may be interrupted. Make work resumable and idempotent.
- If DOM, audio, or clipboard-style capabilities are needed from the background, use the documented offscreen document mechanism.

## Contexts and messaging

- Content scripts run in an isolated world. They can read the page DOM but do not share JavaScript variables with the page. To touch page-level objects, use the documented mechanism for injecting into the main world and treat the page as untrusted.
- Use runtime message passing between content scripts, popup, and the worker with a typed message schema. Validate the sender and payload on receipt. Always handle the case where the receiver is not ready or the worker was asleep.
- Never trust data from the web page. Sanitize anything inserted into extension UI. Do not use raw HTML insertion with page-derived content.
- Do not expose extension internals to web pages unless explicitly needed and restricted by origin.

## Storage

- Use the extension storage areas by purpose: local for larger or sensitive local data, sync for small settings that follow the user (check quota limits), and session for data that should not persist across browser restarts.
- Version your stored data and migrate it on update.
- Do not store secrets in storage areas that sync across devices unless intended.
- Handle quota errors.

## Network observation and modification

- Manifest V3 restricts blocking request modification. Use the declarative request rules system for blocking and header changes, and observation-only listeners for monitoring. Check which capabilities the installed browser version supports.
- Observing requests requires host permissions. Keep them as narrow as the feature allows.
- Handle media and streaming formats responsibly: adaptive streaming uses playlists and segmented delivery, and some content is protected by DRM or terms that you must not circumvent. Do not build features whose purpose is to bypass content protection. Explain the limitation to the user instead.
- Downloads go through the downloads API with user-visible progress. Sanitize file names and handle failures and cancellations.

## Security and privacy

- No remotely hosted code. All executable logic must be packaged in the extension. Do not use dynamic code evaluation.
- Define a strict extension content security policy and avoid inline scripts.
- Collect minimal data. Process locally where possible. Disclose any data sent off-device in the privacy policy and store listing, and obtain consent where required.
- Do not read or transmit page contents, browsing history, or form data beyond what the feature needs.
- Keep API keys out of the package. If a backend is needed, authenticate the extension to it properly and rate limit.

## UI

- Popup, options page, and side panel are small web apps. Apply `enginex-frontend-ux`: accessibility, keyboard support, dark mode, and responsive width.
- Provide clear empty states ("No media found on this page") and explain permission-related failures.
- Show badge or status only when it carries useful information.

## Packaging and review

- Increment the manifest version for every release. Package only required files.
- Test in a fresh browser profile and after an extension update from the previous version (storage migration).
- Store listing, screenshots, permission justifications, and privacy disclosures must match actual behavior. Mismatches are a common rejection cause.
- See `enginex-release-ops` for the extension release checklist.

## Extension-specific mistakes

- Keeping state in worker globals.
- Registering listeners asynchronously so events are lost.
- Requesting all-sites access when a few hosts would do.
- Trusting message senders and page data.
- Using remote scripts or dynamic evaluation.
- Using manifest V2 patterns in a V3 project.
- Forgetting to handle the page being closed or navigated mid-operation.
