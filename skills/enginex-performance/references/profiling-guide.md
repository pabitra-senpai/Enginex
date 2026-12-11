# Profiling Guide

## Contents

1. General method
2. Where to look by platform
3. Reading results
4. Benchmarks that stay honest
5. Performance budgets

## 1. General method

- Profile a **release-like** build. Debug builds add overhead and disable optimizations.
- Use realistic data volumes and a representative device or network profile (throttle it).
- Run multiple times. Discard the first run (warm-up) if measuring steady state, and keep it if measuring cold start.
- Change one variable at a time.
- Record: scenario, environment, number, date, and commit.

## 2. Where to look by platform

| Platform | Tools to use (verify names in current docs) |
|---|---|
| Web | Browser performance panel, Lighthouse, network panel waterfall, bundle analyzer, framework profiler |
| Android | Android Studio profilers (CPU, memory, network, energy), system tracing, baseline profiles, strict mode |
| iOS | Instruments (Time Profiler, Allocations, Leaks, Energy), MetricKit |
| Node and Python services | Built-in profilers, flame graphs, query logs and database explain plans |
| Databases | Query plan output (`EXPLAIN` or the equivalent), slow query log |

## 3. Reading results

- **Flame graph or call tree:** wide blocks are where time goes. Start with the widest block on the critical path.
- **Self time versus total time:** high self time means the function itself is slow. High total with low self time means look at its callees.
- **Memory:** look for steady growth across repeated identical actions (leak), large retained objects, and allocation spikes during scroll or animation (churn).
- **Network waterfall:** look for serialized requests, large payloads, uncached repeats, and long time-to-first-byte.
- **Frame timing:** dropped frames cluster around specific actions. Trace what runs in those frames.

## 4. Benchmarks that stay honest

- Isolate the thing measured. Avoid measuring unrelated setup.
- Prevent the compiler or runtime from optimizing the work away.
- Use enough iterations and report spread (median and a high percentile), not a single number.
- Run on stable hardware. Compare before and after on the same machine.
- Keep benchmark inputs fixed and checked in.

## 5. Performance budgets

Set explicit limits and check them in CI where feasible:

| Budget | Example form |
|---|---|
| Startup or time to interactive | "under N seconds on reference device or throttled profile" |
| Bundle or binary size | "main bundle under N kilobytes compressed" |
| Request count and payload | "first screen under N requests and N kilobytes" |
| Memory | "steady state under N megabytes in scenario X" |
| Frame time | "no sustained frames over the refresh interval during scroll" |

Choose numbers from user needs and measured baselines for this product. Do not copy numbers from elsewhere without a reason.
