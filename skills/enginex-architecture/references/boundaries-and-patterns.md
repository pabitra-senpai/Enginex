# Boundaries and Patterns

## Contents

1. Choosing boundaries
2. Layering that works for most apps
3. Pattern selection table
4. Module and dependency rules
5. Scaling stages
6. Decision record triggers

## 1. Choosing boundaries

Split along reasons to change and along differing rates of change:

- **Domain rules** change when the business changes.
- **UI** changes when design or UX changes.
- **Data access** changes when storage or APIs change.
- **Integrations** change when a third party changes.
- **Infrastructure** (config, logging, DI wiring) changes when deployment changes.

Heuristics for a good boundary:
- A change to one side rarely forces a change on the other.
- The interface between them is small and describable in a few sentences.
- You can test one side with a simple fake of the other.

Heuristics for a bad boundary:
- Two modules always change together. Merge them.
- A module needs to know the internals of another. Move the shared knowledge to one owner.
- Names like `utils`, `helpers`, `common` that keep growing. Split by purpose.

## 2. Layering that works for most apps

```
UI / Presentation   ->  renders state, forwards user intent
Application / Use cases  ->  orchestrates one user-level operation
Domain              ->  entities and rules, no framework imports
Data / Integrations ->  storage, network, device, third-party SDKs
```

Dependencies point downward to the domain through interfaces the inner layer owns. Small apps may collapse use cases into the domain or presentation layer. Do not add a layer without a data transformation or a rule to put in it.

Data passing: use distinct types at boundaries (network model, storage model, domain model, UI model) when they diverge. If they are identical and likely to stay so, share one type and split later.

## 3. Pattern selection table

| Recurring problem | Pattern | Caution |
|---|---|---|
| UI needs predictable state updates | Unidirectional data flow, state holder per screen | One source of truth per piece of state |
| Many ways to do one thing, chosen at runtime | Strategy | Only if variants genuinely exist |
| Build complex objects with many optional parts | Builder or named parameters | Language features often replace it |
| Decouple data source from consumer | Repository | Do not wrap a single trivial call |
| Notify many parties of a change | Observer, event stream | Document ordering and error behavior |
| Add behavior around a call (cache, retry, log) | Decorator, middleware | Keep order explicit |
| Coordinate a multi-step operation with undo or compensation | Command, saga | Only for real multi-step consistency needs |
| Create one shared resource | Dependency injection of a single instance | Avoid hidden global singletons |
| Translate between incompatible interfaces | Adapter | At integration edges only |
| Model a flow with discrete modes | State machine | Prefer for any flow with more than two states |
| Isolate a third-party dependency that may change | Facade or port | Only for volatile or high-risk dependencies |

## 4. Module and dependency rules

- No circular dependencies. Detect with tooling where available.
- Public surface of a module is small and intentional. Internals stay private.
- Feature modules depend on core modules, never on each other directly. Share through core or through explicit contracts.
- Third-party types should not leak through the whole codebase for volatile libraries. Convert at the edge.
- Pin dependency versions through the lockfile. Review new dependencies for license, size, maintenance, and security record.

## 5. Scaling stages

Match the architecture to the real stage:

| Stage | Typical right answer |
|---|---|
| Prototype, one developer, unknown requirements | Simple modules, one deployable, minimal abstraction |
| Product with users, one team | Clear layers, tests on core logic, CI, structured logging |
| Growth with load or many contributors | Extract proven hot spots, add caching and queues where measured, stricter module boundaries |
| Large scale | Service boundaries, independent deploys, platform tooling, only when team and load require it |

Never design for the last stage while at the first.

## 6. Decision record triggers

Write a decision record when the choice is expensive to reverse or affects many modules:

- Choice of framework, database, or hosting.
- Authentication and data model design.
- Sync and conflict-resolution strategy.
- Public API shape and versioning.
- Introducing a new cross-cutting pattern (state management, DI, event bus).
