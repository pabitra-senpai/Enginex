---
name: enginex-architecture
description: Software architecture, system design, and technical decision-making for any application. Use when designing a new app or subsystem, choosing between technologies or approaches, deciding module boundaries, applying SOLID, DRY, KISS, YAGNI, or design patterns, planning a refactor, reducing coupling, managing dependencies, or recording an architecture decision. Also use to judge whether a proposed abstraction is justified or is overengineering.
---

# Enginex Architecture

Covers lifecycle phases 4-5 (strategy, structure). The goal is a structure that is as simple as the problem allows and as flexible as the known future requires, no more.

## Core stance

- Architecture exists to make change cheap and failure contained. If a structure does not do one of those, remove it.
- Fit the existing architecture first. Propose a new one only when the current one cannot satisfy a stated requirement, and then change incrementally.
- Complexity must be paid for by a present, concrete need. Not an imagined one.

## Workflow

1. **List drivers.** Quality attributes that matter for this app, ranked: correctness, security, latency, offline support, scalability, cost, time to ship, team size, operability. Two or three top drivers decide most choices.
2. **Draw boundaries.** Split by reasons to change, not by technical layer names alone. See [boundaries](references/boundaries-and-patterns.md).
3. **Fix dependency direction.** Stable, abstract, business-critical code must not depend on volatile details (UI, framework, database, network). Dependencies point inward toward the domain.
4. **Define contracts.** Each boundary gets a small explicit interface: inputs, outputs, errors, and ownership of data.
5. **Choose patterns last,** only where a recurring problem appears. See the pattern table in the reference.
6. **Record decisions.** For anything costly to reverse, write a decision record using `../enginex/templates/decision-record.md` (installed alongside this skill).
7. **Validate with scenarios.** Walk three real scenarios through the design: the main flow, a failure flow, and a change request. If the change request touches many modules, the boundaries are wrong.

## Principles and their limits

| Principle | Use it to | Do not use it to |
|---|---|---|
| Single Responsibility | Separate things that change for different reasons | Split every function into its own class |
| Open/Closed | Add behavior by extension at known variation points | Add plugin hooks "just in case" |
| Liskov Substitution | Keep subtypes honest about contracts | Force inheritance where composition is simpler |
| Interface Segregation | Keep interfaces small and client-specific | Create one interface per method |
| Dependency Inversion | Isolate volatile details behind interfaces owned by the consumer | Wrap every library in an adapter |
| DRY | Remove duplicated knowledge (a rule written twice) | Merge code that is merely similar but changes independently |
| KISS | Choose the simplest design that meets requirements | Avoid necessary structure |
| YAGNI | Defer features and abstractions with no current use | Ignore known near-term requirements stated by the user |

Rule of three: tolerate duplication twice, extract on the third occurrence, and only when the copies change for the same reason.

## Overengineering detector

Stop and simplify if you see:

- An interface with exactly one implementation and no test or platform reason for it.
- A generic framework built for a single use case.
- More layers than data transformations (a pass-through service calling a pass-through repository).
- Configuration for things that never vary.
- Patterns named in the code with no problem they solve (factory that builds one thing, singleton that holds nothing).
- Microservices, event buses, or plugin systems for a small single-team app.

Also detect underengineering:

- Business rules inside UI handlers.
- Direct database or network calls scattered across screens.
- Global mutable state shared across modules.
- Copy-pasted logic that must stay consistent.
- No clear place to put a new feature.

## Technology selection

Pick by evaluating, not by fashion:

| Criterion | Question |
|---|---|
| Fit | Does it solve this problem natively? |
| Maturity | Maintained, versioned, documented, widely used? |
| Team fit | Does the owner already know it, or can learn it in time? |
| Lock-in | How hard is it to leave? Is data portable? |
| Cost | Licensing, hosting, free-tier limits, bundle or binary size |
| Risk | Security record, breaking-change history, bus factor |

Prefer boring, well-understood technology for the core. Take novelty risk only where it buys a decisive advantage.

## Refactoring rules

- Behavior must not change. Establish tests first (see `enginex-testing`). If none exist, add characterization tests.
- Refactor in small, individually buildable steps. Commit or checkpoint between them.
- Never mix refactoring with feature changes in the same step.
- Stop when the target change becomes easy. Do not keep going for taste.

## Exit gate

Boundaries, dependency direction, data ownership, and error model are described. Significant decisions are recorded. Then continue with `enginex-app-logic` for behavior and the relevant platform skill for structure specifics.
