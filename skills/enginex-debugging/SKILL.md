---
name: enginex-debugging
description: Systematic debugging and root-cause analysis for any stack - reproducing bugs, reading stack traces and logs, isolating failures, bisecting regressions, diagnosing crashes, hangs, race conditions, memory leaks, data corruption, build failures, and "works on my machine" problems. Use whenever something is broken, behaves unexpectedly, fails intermittently, or a previous fix did not work. Enforces hypothesis-driven investigation and a regression test for every fix.
---

# Enginex Debugging

A bug is a gap between what you believe the system does and what it actually does. Debugging closes that gap with evidence. Do not guess-and-patch.

## The loop

1. **Define the failure precisely.** Expected behavior, actual behavior, exact error text, frequency (always, intermittent), first seen, and what changed recently.
2. **Reproduce it.** Find the smallest, most reliable reproduction. If it cannot be reproduced, gather more evidence (logs, environment, versions, user steps) instead of changing code.
3. **Read the evidence.** Error message, full stack trace (read from the first frame in your code), logs around the event, and the inputs. Quote the exact text. Do not paraphrase from memory.
4. **Form hypotheses.** List two or three plausible causes ranked by likelihood and by cost to test.
5. **Test one hypothesis at a time** with the cheapest discriminating experiment: a log line, a breakpoint, a minimal script, a toggled flag, a bisect step. Record the result.
6. **Find the root cause,** not the nearest symptom. Ask "why" until you reach a cause that, if fixed, makes the failure impossible.
7. **Fix the cause** with the smallest change.
8. **Prove it.** Write a regression test that fails before and passes after. Re-run the original reproduction. Run the surrounding test suite.
9. **Look for siblings.** Search for the same pattern elsewhere in the codebase.
10. **Report** the cause, the fix, the evidence, and what remains unverified.

Use the symptom table below to pick the first move.

## Symptom table

| Symptom | First suspects | First move |
|---|---|---|
| Crash with stack trace | Null or missing value, wrong type, out-of-range index, lifecycle misuse | Read the top frame in your code and inspect the values there |
| Works locally, fails in production | Environment variables, versions, data differences, permissions, network, build flags | Diff configuration and versions. Compare logs |
| Intermittent failure | Race condition, timing, caching, shared state, external dependency | Add correlation logging, run repeatedly, stress concurrency |
| Slow or hanging | Blocking call, deadlock, missing timeout, N+1 queries, infinite loop | Capture a thread dump or profile while it hangs |
| Memory growth | Leaked listeners or references, unbounded cache, retained screens | Compare memory snapshots across repeated actions |
| Wrong data | Bad migration, stale cache, time zone, rounding, concurrent write | Inspect the actual stored data and trace its write path |
| Regression after change | The change itself or an indirect dependency | Bisect over commits or revert-and-compare |
| Build or dependency failure | Version mismatch, lockfile drift, missing native toolchain, cache | Read the first error, not the last. Clean build. Check versions |
| UI not updating | State not observed, mutation instead of new value, wrong thread, stale key | Log state changes and verify the render trigger |
| Request fails | Wrong URL or method, auth, CORS or network policy, payload shape, TLS | Reproduce the request outside the app and compare |

## Rules

- **Change one thing at a time.** Multiple simultaneous changes destroy the evidence.
- **Do not trust assumptions.** Verify values, versions, and which code path actually runs. Confirm the code you edit is the code that executes (stale builds, caches, wrong environment).
- **Read the first error.** Later errors are often consequences.
- **Do not fix by suppression.** Catching and ignoring an error, adding a delay, or disabling a check is not a fix.
- **Do not fix by rewriting** unless evidence shows the design is the cause.
- **Remove temporary debugging code** before delivering.
- **Keep sensitive data out of debug output.**
- **If stuck:** explain the problem in full to yourself or the user, shrink the reproduction further, check the most recent change, and re-verify the "obvious" facts.

## Bisecting

When a bug appeared between two known states:
1. Identify a known-good and known-bad point (commit, release, or dependency version).
2. Test the midpoint. Move the good or bad marker accordingly. Repeat.
3. When you find the first bad change, read it for the cause. Use the version control tool's bisect feature when available.

## Reporting a diagnosis

```
Symptom:      <what the user sees>
Reproduction: <steps or command>
Root cause:   <what is actually wrong and where, with file and line>
Evidence:     <log, trace, value, or experiment result>
Fix:          <what changed and why this addresses the cause>
Regression test: <name, and that it failed before and passes after>
Related risk: <similar code elsewhere, or none found>
Unverified:   <anything not confirmed>
```

If the root cause is not proven, say "most likely cause" and describe how to confirm.
