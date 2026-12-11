---
name: enginex-platform-android
description: Android engineering facts and practices for Kotlin apps - Jetpack Compose and View UI, Material Design 3, app architecture with ViewModel and unidirectional data flow, lifecycle handling, navigation, Room and DataStore persistence, WorkManager background work, coroutines and Flow, permissions, Gradle and release builds, ProGuard or R8, and Play Store readiness. Use for any Android app, widget, launcher, utility, or service work, in combination with the universal enginex skills.
---

# Enginex Platform: Android

Platform-specific layer. Universal principles still come from `enginex`, `enginex-architecture`, `enginex-app-logic`, `enginex-security`, and `enginex-testing`. Anything version-sensitive below must be confirmed against the project's Gradle files and current Android documentation before use.

## First, inspect

- `compileSdk`, `targetSdk`, `minSdk`, Kotlin and Android Gradle Plugin versions, and whether the version catalog is used.
- UI toolkit: Jetpack Compose, XML Views, or mixed. Follow what exists.
- DI approach (Hilt, Koin, manual), persistence (Room, DataStore, files), async model (coroutines and Flow), navigation approach.
- Manifest: permissions, exported components, services, receivers, intent filters.
- Build types, flavors, signing config, shrinker rules.

## Architecture defaults (when the project has none)

- Single-activity app with navigation between screens.
- Per screen: a `ViewModel` that exposes one immutable UI state object through `StateFlow`, receives user events, and talks to repositories. UI renders state and sends events upward.
- Repositories own data access and hide whether data comes from network, database, or files.
- Domain logic lives outside UI classes so it can be unit tested without the Android framework.
- Keep `Context` out of ViewModels and domain classes. If a system service is needed, hide it behind an interface or use the application context deliberately.

## Lifecycle and process death

- Activities and fragments can be recreated at any time (rotation, theme change, process death). State that matters lives in a ViewModel, and state that must survive process death is saved (saved state handle or persistence).
- Collect flows in a lifecycle-aware way so collection stops when the UI is not visible.
- Tie coroutines to the correct scope (ViewModel scope, lifecycle scope). Never use global scope for work tied to a screen.
- Do not hold references to Activities, Views, or Contexts in long-lived objects (leaks).

## Compose specifics

- Hoist state. Composables are functions of state. Side effects go in the designated effect APIs, not in composable bodies.
- Provide stable keys for lazy list items. Avoid heavy work during composition. Use `remember` and derived state deliberately.
- Read theme values from the Material theme (color scheme, typography, shapes), not literals.
- Support dynamic color where appropriate, dark theme, large font scale, and window size classes for adaptive layouts.
- Add semantic descriptions for icon buttons and custom components. Keep touch targets at 48 dp or more.
- Preview composables with sample data for each state.

## Data and background work

- Room for structured local data. Define schemas with migrations. Export the schema for tracking. Test migrations.
- DataStore for small settings. Do not use it as a database.
- Work that must complete even if the app closes: WorkManager with constraints and unique work names. Long user-visible tasks may need a foreground service of the correct type, with the matching manifest declaration and permission.
- Avoid exact alarms, wake locks, and permanent background services unless the feature truly needs them. The platform restricts background execution and battery use, and rules change by OS version, so check the current documentation.
- Network calls off the main thread, with timeouts, cancellation, and error mapping to domain errors.

## Permissions and privacy

- Request permissions at the point of use, with a rationale. Handle denial and "don't ask again" paths. Prefer system pickers (photo picker, file picker) over broad storage permissions.
- Scoped storage rules apply to files. Use the Storage Access Framework or MediaStore APIs as documented for the target SDK.
- Declare only what you use. Match the store's data safety form to actual behavior.
- Notifications need a channel, and on newer OS versions a runtime permission. Verify for the target SDK.
- Unexported components by default. Export a component only with intent, and validate incoming intent data.

## Build and release

- Release builds: enable code shrinking and resource shrinking, then test the release artifact. Add keep rules for reflection and serialization libraries as their documentation requires.
- Signing keys stay out of the repository. Back up the keystore securely.
- Use the version catalog or a single place for dependency versions. Avoid dynamic version ranges.
- Run lint (the Android lint tooling) and fix warnings that matter. Check the app on a low-end device profile.
- See `enginex-release-ops` for the release checklist.

## Android-specific mistakes

- Doing disk or network work on the main thread.
- Leaking Activity context through singletons, callbacks, or static fields.
- Ignoring configuration changes, losing state on rotation.
- Hardcoded dimensions and colors that break dark mode and large fonts.
- Requesting all permissions on first launch.
- Calling an API newer than `minSdk` without a version check.
- Shipping a release build without testing the shrunk artifact.

## Verification note

If the Android SDK, an emulator, or a device is not available in the environment, you cannot run a build. Say so, mark results as Reasoned, and give the exact Gradle commands (for example the assemble and test tasks of the project) for the user to run.
