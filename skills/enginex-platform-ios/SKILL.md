---
name: enginex-platform-ios
description: iOS engineering facts and practices for Swift apps - SwiftUI and UIKit, Apple Human Interface Guidelines, app architecture, Swift concurrency with async/await and actors, persistence with SwiftData, Core Data or files, Keychain, background tasks, permissions and privacy declarations, signing, TestFlight, and App Store review readiness. Use for any iPhone, iPad, or Apple-platform app work, in combination with the universal enginex skills.
---

# Enginex Platform: iOS

Platform-specific layer. Universal principles come from the other enginex skills. Confirm version-sensitive APIs against the project's deployment target and current Apple documentation. If Xcode is not available in the environment, you cannot build. Say so and mark results Reasoned.

## First, inspect

- Minimum deployment target, Swift version, Xcode project or Swift Package structure.
- UI framework (SwiftUI, UIKit, or mixed), concurrency style, persistence layer, dependency management (Swift Package Manager or CocoaPods).
- Capabilities and entitlements, `Info.plist` usage descriptions, privacy manifest, app extensions.

## Architecture defaults (when the project has none)

- Separate views from logic. Views render state. An observable model or view model holds state and calls services.
- Use value types (structs, enums) for models. Use enums with associated values for loading, loaded, and error states.
- Services behind protocols to allow fakes in tests.
- Keep business logic free of UI framework imports.

## Concurrency

- Use structured concurrency (`async`/`await`, task groups). Tie tasks to view lifetime so they cancel when the view goes away.
- UI updates run on the main actor. Mark UI-facing types accordingly.
- Protect shared mutable state with actors or confinement. Pay attention to sendability warnings. Do not silence them without understanding.
- Avoid blocking the main thread with disk, network, or heavy computation.

## SwiftUI specifics

- Choose the right property wrapper or observation mechanism for the deployment target. The recommended approach changed across OS releases, so check the project's minimum version and follow the project's existing choice.
- Give list items stable identity. Avoid heavy work in view bodies. Break large views into small ones.
- Support Dynamic Type, Dark Mode, VoiceOver labels, and Reduce Motion.
- Respect safe areas and adapt layouts for iPad and different orientations.
- Use system components and standard navigation patterns so behavior feels native.

## Data, privacy, and security

- Credentials and tokens go in the Keychain, never in user defaults or plain files.
- Choose persistence by need: small settings in user defaults, structured data in the project's chosen store (SwiftData or Core Data), documents as files. Plan migrations.
- Add a usage description string for every protected resource you access, and request permission at the moment of need.
- App Transport Security expects HTTPS. Do not add blanket exceptions.
- Keep the privacy manifest and App Store privacy details consistent with the SDKs and data actually used.

## Background and system integration

- Background execution is limited. Use the documented background task APIs, background URL sessions for transfers, and push notifications for server-driven updates. Do not rely on long-running background loops.
- App extensions (widgets, share, notification) have strict memory and time limits and separate targets. Share data through an app group when needed.
- Handle app lifecycle: scene phase changes, interruption, and termination.

## Build and release

- Automatic or manual signing configured correctly. Version and build numbers incremented.
- Test on physical devices and across supported OS versions before submission. Use TestFlight for staged testing.
- Review the current App Store Review Guidelines against the features, payments, accounts, and content in the app.
- See `enginex-release-ops` for the release checklist.

## iOS-specific mistakes

- UI updates off the main actor.
- Storing secrets in user defaults.
- Missing usage description strings causing crashes or rejection.
- Not handling permission denial.
- Fixed layouts that break with Dynamic Type or on iPad.
- Retain cycles in closures (use capture lists where appropriate).
- Assuming background work will keep running.
