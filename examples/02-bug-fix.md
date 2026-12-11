# Example 2: "The app crashes when I open Settings after logging out"

**Task type:** Bug.
**Skills loaded:** `enginex`, `enginex-debugging`, `enginex-testing`, plus the platform skill.

## Define and reproduce

- Expected: Settings opens and shows a signed-out state.
- Actual: crash on opening Settings after logout.
- Reproduction: sign in, sign out, open Settings. Crashes every time. Does not crash on a fresh install.
- Evidence: stack trace top frame in the Settings screen code, a null value dereferenced where the user profile is read.

## Hypotheses

1. The Settings screen assumes a profile always exists. Cheap to test: inspect the line.
2. Logout clears the profile before the screen is torn down, so a lingering observer reads a missing value. Test by logging order of events.
3. A stale cache returns an invalid object. Less likely, since a fresh install is fine.

## Experiment and root cause

Reading the code confirmed hypothesis 1 and showed the cause of hypothesis 2: logout clears the profile, the Settings screen was created afterwards from a saved route, and its initializer reads the profile without handling absence. Root cause: the screen's state model has no signed-out variant.

## Fix

Add a signed-out variant to the screen state and render it. Do not catch the exception, which would hide the real gap.

## Regression test

A test that builds the Settings state with no profile. It failed before the fix with the same null error, and passes after. The original reproduction no longer crashes.

## Siblings

Searched for other screens reading the profile without a null path. Found one more (Account screen) with the same pattern. Reported it with file and line, not silently changed, because it was outside the request. The user then asked for it, and the same test pattern was applied.

## Report

Root cause with file and line, fix, regression test name, and the verification level for each claim. Nothing left unverified except behavior on devices not available in the environment, which was stated.
