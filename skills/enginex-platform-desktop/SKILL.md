---
name: enginex-platform-desktop
description: Desktop and cross-platform application engineering - Electron, Tauri, Flutter, React Native, and native desktop apps. Covers process and security models, IPC design, windowing, native integration, file system access, auto-update, code signing and notarization, packaging per operating system, and cross-platform trade-offs. Use when building or changing a desktop app, a cross-platform mobile and desktop codebase, or a web-technology app wrapped in a native shell.
---

# Enginex Platform: Desktop and Cross-Platform

Platform-specific layer. Confirm framework APIs and security defaults against the installed version and current documentation, because they change between releases.

## First, inspect

- Framework and version, supported operating systems, packaging and update tooling, signing setup.
- Process model: which code runs in the privileged process and which in the UI process.
- How the UI talks to native capabilities (IPC, plugins, platform channels).

## Choosing a framework (for new work)

| Option | Strengths | Trade-offs |
|---|---|---|
| Electron | Mature, huge ecosystem, same web stack everywhere | Large install size and memory use, bundles its own browser engine and runtime that need regular updates |
| Tauri | Small binaries, uses the system webview, Rust backend with a permission model | Webview differences across operating systems, Rust skills needed for native parts |
| Flutter | One codebase for mobile and desktop, consistent rendering, strong performance | Non-native widgets, larger runtime, platform integration through plugins |
| React Native | Shares skills with React, native components on mobile | Desktop support depends on community or vendor projects, native module upkeep |
| Fully native | Best platform fit and performance | Separate codebases per platform |

Pick by team skills, required native integration, size and memory budget, and update needs. Do not switch frameworks inside an existing project without an explicit request.

## Security model (critical for web-technology shells)

The UI layer renders content that can be attacked (injected markup, remote pages). Keep the privileged side small.

- Keep the renderer or webview unprivileged. Do not give it direct access to the file system, shell, or Node-style APIs.
- Expose a minimal, explicit API from the privileged side. Validate every argument and the caller on each call. Do not expose generic "run command" or "read any path" bridges.
- For Electron: keep context isolation enabled, node integration disabled in renderers, sandbox enabled, use a preload script with a narrow bridge, restrict navigation and new windows, and set a content security policy. Verify these defaults for the installed version.
- For Tauri: grant only the capabilities and permissions the app needs, scope file system and network access narrowly, and set a content security policy.
- Load only local packaged content for the main UI. If remote content is required, isolate it and never give it privileged access.
- Never embed secrets in the app package. It can be unpacked.
- Verify update packages and serve updates over HTTPS from a trusted source with signature checks.

## IPC and architecture

- Treat IPC like a network API: versioned messages, validated payloads, typed results, explicit errors.
- Keep business logic in a shared core that is independent of the shell, so it can be tested without a window.
- Long tasks run off the UI thread or process. Report progress and support cancellation.
- Single-instance behavior, deep links, and protocol handlers need explicit handling.

## Desktop UX conventions

- Respect each operating system's conventions: menu bar placement, keyboard shortcuts, window controls, file dialogs, notifications, tray behavior, and dark mode.
- Support keyboard-first use, resizable windows, high-DPI displays, multiple monitors, and window state restoration.
- Persist user data in the OS-recommended application data locations, not next to the executable. Handle permission errors and read-only locations.
- Support drag and drop and clipboard where users expect it.

## Files and data

- Use atomic writes (write a temporary file then rename) for important data. Handle partial writes and crashes.
- Handle long paths, special characters, case sensitivity differences, and different path separators.
- Version stored data and migrate on launch.

## Packaging and distribution

- Per operating system: installer or archive format, code signing, and for macOS notarization. Unsigned apps trigger warnings or block installation. Check each platform's current requirements.
- Provide an update mechanism with rollback or a safe failure mode.
- Test installation, upgrade, and uninstall on clean machines or virtual machines, not only on the dev machine.
- Keep build scripts reproducible and CI-driven per platform.

## Cross-platform codebase rules

- Isolate platform differences behind small interfaces. Put the differences in one place.
- Never assume path separators, line endings, case sensitivity, available fonts, or keyboard layouts.
- Test on every claimed platform, or state which were not tested.
- Prefer feature detection to platform checks scattered through code.

## Desktop-specific mistakes

- Exposing powerful native APIs to the UI layer without validation.
- Loading remote content with privileged access.
- Storing user data in the installation folder.
- Shipping without signing, then discovering install blocks.
- Blocking the UI process with heavy synchronous work.
- Testing only on the development operating system.
