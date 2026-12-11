---
name: enginex-performance
description: Performance engineering for any app - profiling and bottleneck analysis, startup time, memory and resource management, CPU and rendering speed, smooth scrolling and animation, network efficiency, bundle and binary size, background work, and battery use. Use when anything is slow, laggy, janky, heavy, memory-hungry, battery-draining, or large, or when a change touches a hot path, a long list, startup, or large data. Enforces measure-first optimization.
---

# Enginex Performance

Covers lifecycle phase 9 (performance audit) and targeted optimization work. The rule: **measure, find the real bottleneck, change one thing, measure again.**

## Workflow

1. **Define the target.** A number and a scenario: "cold start under 2 seconds on a mid-range device", "scroll at the display refresh rate with 1000 items", "page interactive in under 3 seconds on a mid-range phone over a slow connection".
2. **Reproduce and measure the baseline** with a profiler or timing, on realistic data and a representative device or environment. Never rely on a fast developer machine alone.
3. **Locate the bottleneck.** Use the profiler's output, not intuition. See [profiling-guide](references/profiling-guide.md).
4. **Fix the largest cost first.** Apply the cheapest change that addresses it.
5. **Re-measure.** Keep the change only if the number improved and nothing regressed.
6. **Guard it.** Add a benchmark, budget, or test so the regression cannot return silently.

If you cannot measure in your environment, say so, reason from complexity and known costs, and label the result **Reasoned**, not **Verified**.

## Optimization order (highest return first)

1. **Do less work.** Remove unnecessary computation, requests, renders, and re-parsing. Cache results that are expensive and stable.
2. **Do it later.** Defer non-critical work until after first paint or first interaction. Lazy load code, screens, and images.
3. **Do it elsewhere.** Move heavy work off the UI or request thread to a background worker, or to the server, or to a precomputation step.
4. **Do it in smaller pieces.** Paginate, stream, chunk, and virtualize.
5. **Do it more efficiently.** Better algorithm or data structure, then lower-level tuning last.

## Checklists by area

**Startup**
- Defer initialization of libraries and services not needed for the first screen.
- Avoid synchronous disk and network on the startup path.
- Keep the first screen light and render something quickly, then fill in.

**CPU and algorithms**
- Check complexity of anything inside loops over user data.
- Avoid repeated work: hoist invariants, memoize pure expensive functions with bounded cache size.
- Avoid heavy synchronous work on the UI thread. Break long tasks or offload.

**Memory**
- Release references on lifecycle end: listeners, observers, timers, subscriptions, callbacks that capture screens.
- Do not hold large objects in static or long-lived scope.
- Bound every cache and queue.
- Load images at display size. Decode and cache sensibly.
- Stream large files instead of loading into memory.

**Rendering and lists**
- Virtualize long lists. Stable keys and sizes. Cheap item layout.
- Avoid layout thrash (reading layout then writing in a loop) and deep or excessive nesting.
- Limit overdraw and expensive effects (blur, shadows, large gradients) on low-end devices.

**Network**
- Batch and coalesce requests. Avoid waterfalls where one request waits on another unnecessarily.
- Compress payloads, send only needed fields, use conditional requests and HTTP caching.
- Use pagination and incremental sync.
- Timeouts, retries with backoff, and cancellation of requests no longer needed.

**Background work and battery**
- Use the platform's scheduled-work mechanisms with constraints (network, charging) instead of long-lived custom loops.
- Avoid wake-ups and polling. Prefer push or event-driven updates.
- Batch network activity. Stop work when the app is not visible unless required.

**Bundle and binary size**
- Audit dependencies. Remove unused ones. Prefer lighter alternatives for small needs.
- Split code by route or feature. Tree-shake. Compress and size assets correctly.
- Enable the platform's code shrinking and resource optimization for release builds.

## Anti-patterns

- Optimizing code that is not on the profile.
- Micro-optimizations that damage readability for no measured gain.
- Caching without invalidation, then shipping stale data.
- "Fixing" slowness with a bigger server before checking queries.
- Measuring in debug builds and extrapolating to release.
- Testing only on small datasets.

## Exit gate

Targets stated, baseline and after-numbers recorded (or marked Reasoned), no regression in correctness, and a guard in place for important paths.
