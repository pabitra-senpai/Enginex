# Enginex Skill Map

Use this map to pick skills by the words and situations in the request. Load the smallest set that covers the task.

## By intent

| If the request mentions or implies | Load |
|---|---|
| "build an app", "new project", "from scratch", "design the system" | `enginex-discovery`, `enginex-architecture`, then the platform skill |
| "add a feature", "implement", "support X" | `enginex-discovery`, `enginex-project-update` if code exists, relevant specialists |
| "bug", "crash", "error", "not working", "regression", "stack trace" | `enginex-debugging`, `enginex-testing` |
| "slow", "lag", "jank", "memory", "battery", "startup", "bundle size" | `enginex-performance` |
| "secure", "auth", "token", "password", "privacy", "vulnerability", "permissions" | `enginex-security` |
| "UI", "screen", "layout", "design", "responsive", "accessibility", "animation" | `enginex-frontend-ux` |
| "API", "database", "schema", "cache", "sync", "offline", "migration" | `enginex-backend-data` |
| "state", "rules", "workflow", "queue", "retry", "concurrency", "race" | `enginex-app-logic` |
| "refactor", "clean up", "restructure", "technical debt" | `enginex-architecture`, `enginex-testing` |
| "tests", "coverage", "CI", "flaky" | `enginex-testing`, `enginex-release-ops` |
| "release", "build", "deploy", "version", "store", "changelog" | `enginex-release-ops` |
| "update my project", "here is my source", "apply these changes" | `enginex-project-update` |

## By platform

| Platform | Skill |
|---|---|
| Android, Kotlin, Compose, Gradle | `enginex-platform-android` |
| iOS, Swift, SwiftUI, Xcode | `enginex-platform-ios` |
| Next.js, React, TypeScript, Vercel, static sites | `enginex-platform-web` |
| Electron, Tauri, Flutter, React Native, desktop shells | `enginex-platform-desktop` |
| Telegram or other chat bots, webhooks, long polling | `enginex-platform-bots` |
| Chrome or Edge extensions, Manifest V3 | `enginex-platform-extensions` |

A task can need several platform skills (for example a Next.js admin panel plus a Telegram bot plus an Android client). Load each one for its own component.

## Composition examples

- **New Telegram bot with a web dashboard:** discovery, architecture, backend-data, platform-bots, platform-web, security, testing, release-ops.
- **Fix a crash in an Android app:** debugging, platform-android, testing.
- **Add offline mode to a mobile app:** discovery, backend-data, app-logic, testing, platform-android or platform-ios.
- **Speed up a slow Next.js page:** performance, platform-web, testing.
- **Apply a change to an uploaded zip project:** project-update, then the specialists the change touches.

## Conflict resolution

If two skills give different guidance, use this order:
1. The user's explicit instruction.
2. The existing project's conventions.
3. The platform skill (platform facts beat generic advice).
4. The universal skills.
