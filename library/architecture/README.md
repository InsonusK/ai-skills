# Architecture catalog

Reusable architecture for repository families: capabilities describe what an application needs; variation points define architectural choices and guarantees; spec/stack skills implement those choices.

## Sections

| Section | Purpose |
|---|---|
| [authoring](authoring/README.md) | Procedures for creating kinds, feature maps, VP maps and VP deliveries |
| [docs](docs/README.md) | Declared kinds, their capabilities, implementation state and ordered task context |
| [spec](spec/), [Go](go/), [.NET](dotnet/), [Python](python/) | Current Service VP contracts and stack realizations |

## Repository kinds

Only [Service / Application](docs/service/README.md) is declared today. CLI, HTTP/gRPC, messaging and workers are interfaces/execution forms within this kind. Agent-team services are a future direction, not an already declared second kind.

## Model

Service starts from one executable base with attachable VPs. Its capability model preserves the established Common/testing, storage and task dependencies, adding CLI as synchronous input. See [feature-map](docs/service/feature-map.md) and [VP-map](docs/service/vp-map.md).

## Layout

Implementation paths are currently flat. The owner has scheduled the Service move to per-kind implementation roots within the current refactoring workpackage, without waiting for a second kind. See [Go](docs/service/layouts/go.md), [.NET](docs/service/layouts/dotnet.md), [Python](docs/service/layouts/python.md) and [base capability owners](docs/service/base-capabilities.md). The [second-kind migration](docs/service/backlog/second-kind-layout.md) records that migration to implementation/service and removal of its temporary authoring instruction.

## Variation points by application type

Applicability and explicit language readiness are in [VP-map](docs/service/vp-map.md#status).

## Status

[Feature-map](docs/service/feature-map.md) owns capability coverage; [VP-map](docs/service/vp-map.md#status) owns spec/language readiness.

## Library candidates

Existing candidates require [a separate review](docs/service/backlog/fixed-code-libraries.md). Their earlier list is retained as [historical evidence](agent/design-rethink/wave-3/roadmap-source.md#library-candidates).

## Decisions already implemented

The [decision index](docs/service/decisions.md) preserves record owners and declared status.

## Decisions waiting for their variation point

See [planned work](docs/service/vp-map.md#planned-work).

## Decisions and open questions of the queued VPs

See [open questions](docs/service/vp-map.md#open-questions).

## Backlog

Use the [Service task queue](docs/service/backlog/README.md#queue). Each item has a card with origin/context, scope, start condition, expected result and validation. The queue includes auditing library/common-workflow/architecture and the old library/{stack}/architecture catalogs before any retirement.
