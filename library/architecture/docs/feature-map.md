# Service / Application feature map

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](catalog.md#maintenance).

This map preserves the existing [Service feature reference](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md),
now generalized with CLI input. It describes the intended application family and
its capability dependencies independently of current VP packaging. Common covers
the owner-selected DomainLogic, AppLogging and bundled TestConformance contract.
A missing implementation does not remove a required feature or change IsCommon.

## Baseline contract and runtime anchors

The intended baseline includes runtime/domain behavior, logging, and Cucumber,
coverage, mutation and report delivery. The current startup-only examples anchor
the runtime structure below; their existence does not prove that every part of
the Common testing contract is delivered. Those gaps belong in the separate
[feature-to-VP coverage](feature-vp-coverage.md), not in a smaller feature model.

- **go**: [cmd/todo/main.go](../go/base-plateau-in-go.skill/examples/cmd/todo/main.go), [internal/command](../go/base-plateau-in-go.skill/examples/internal/command), [internal/domain/entity](../go/base-plateau-in-go.skill/examples/internal/domain/entity), [internal/api/startup](../go/base-plateau-in-go.skill/examples/internal/api/startup), [internal/api/core/entry](../go/base-plateau-in-go.skill/examples/internal/api/core/entry).
- **python**: [src/todo/main.py](../python/base-plateau-in-python.skill/examples/src/todo/main.py), [src/todo/command](../python/base-plateau-in-python.skill/examples/src/todo/command), [src/todo/domain/entity](../python/base-plateau-in-python.skill/examples/src/todo/domain/entity), [src/todo/api/startup](../python/base-plateau-in-python.skill/examples/src/todo/api/startup), [src/todo/api/core/entry](../python/base-plateau-in-python.skill/examples/src/todo/api/core/entry).
- **dotnet**: [src/App/App.Host/Program.cs](../dotnet/base-plateau-in-dotnet.skill/examples/src/App/App.Host/Program.cs), [src/Modules/Todo/Todo.Commands](../dotnet/base-plateau-in-dotnet.skill/examples/src/Modules/Todo/Todo.Commands), [src/Modules/Todo/Todo.Application](../dotnet/base-plateau-in-dotnet.skill/examples/src/Modules/Todo/Todo.Application), [src/Modules/Todo/Todo.Domain](../dotnet/base-plateau-in-dotnet.skill/examples/src/Modules/Todo/Todo.Domain), [src/App/App.Host/Api/Startup](../dotnet/base-plateau-in-dotnet.skill/examples/src/App/App.Host/Api/Startup), [src/App/App.Host/Api/Core/Entry](../dotnet/base-plateau-in-dotnet.skill/examples/src/App/App.Host/Api/Core/Entry).

## Capability tree and dependencies

The root is Service / Application. Inbound is optional; selecting InboundSync
requires at least one HTTP, gRPC or CLI interface. Persistent and Cache storage
are independently selectable kinds; engine choices within each kind are
alternatives. Criticality is per task type: one application can have both
Critical and NonCritical tasks. Outbox buffers calls through TaskBox and reuses
OutboundSync's protocol adapters. A synchronous broker publication API is not
itself buffered delivery.

@import "./diagrams/features.mmd" {as="mermaid"}

Mandatory bundles are nested in Common, including all four TestConformance
members. Every drawn edge uses the reference's typed labels. Dotted Requires
arrows point from the dependent feature to its prerequisite; the two
`Requires (any of storage)` arrows form one OR group. Health and ExternalDataCache
are identified catalog extensions to the reference.

## Features

| Feature | Meaning | IsCommon | Evidence |
|---|---|---|---|
| `DomainLogic` | Application/domain behavior, invariants and command execution. | Yes | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `AppLogging` | Application logging, with selected payload/correlation policies. | Yes | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `TestConformance` | Bundled behavior, coverage, mutation and reporting contract. | Yes | [source 1](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means), [source 2](../../testing/core/solution-conformance-testing.skill/solution-conformance-testing.skill.md#goal) |
| `CucumberTest` | Executable behavior/conformance scenarios. | Yes | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `CodeCoverageTest` | Measure code exercised by the conformance tests. | Yes | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `MutationTest` | Check that tests detect behavior changes. | Yes | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `TestReports` | Publish readable behavior, coverage and mutation reports. | Yes | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Inbound` | Application input interfaces. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `InboundSync` | Synchronous request/response input interfaces. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `HttpApi` | HTTP input. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `GrpcApi` | gRPC input. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `CliApi` | Command-line input. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `InboundAsync` | Asynchronous input via consumers. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `MessageConsumer` | Message-consumption capability. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `KafkaConsumer` | Kafka message input. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `RabbitMQConsumer` | RabbitMQ message input. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Inbox` | Inbox processing over the service work queue. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Storage` | Storage capability, persistent and/or cache. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Persistent` | Persistent storage. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `PostgreSQL` | PostgreSQL persistent-store realization. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `SQLite` | SQLite persistent-store realization. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Cache` | Cache storage, independently selectable with persistent storage. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Redis` | Redis cache-store realization. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `InMemory` | In-process cache-store realization. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `TaskBox` | Tasks stored now and executed later by a worker. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `NonCritical` | Task types allowed in cache or persistent storage. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Critical` | Task types requiring persistent storage. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Outbound` | External calls and buffered dispatch. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `OutboundSync` | Direct external calls, including broker publication APIs. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `HttpClient` | Direct external HTTP API calls. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `GrpcClient` | Direct external gRPC API calls. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `KafkaProducer` | Direct Kafka publication calls. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `RabbitMQProducer` | Direct RabbitMQ publication calls. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Outbox` | Outbound calls buffered as TaskBox tasks. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Metric` | Application/management metrics. | No | [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `Health` | Liveness/readiness for a long-running execution context. | No | [source](../spec/vp-health.skill/vp-health.skill.md#goal) |
| `ExternalDataCache` | Cache selected external API results. | No | [source](../agent/design-rethink/wave-3/roadmap-source.md#decisions-and-open-questions-of-the-queued-vps) |

## Interfaces and execution lifetime

CLI normally parses one action and exits. HTTP/gRPC/listeners and a background
task worker need a suitable long-running execution context. A CLI can enqueue
TaskBox work for another process; selecting TaskBox does not silently keep CLI
alive. A worker/startup/batch composition may have no Inbound feature selected.
The feature map does not require every selected interface and worker to run in
one process. Lifecycle constraints belong to the VP realization/composition.

## Scope and coverage limits

Commonality describes this owner-selected family contract; runtime paths are
implementation anchors, not a proof of every baseline guarantee. TestConformance
is a real bundled capability, not an excluded infrastructure detail. The root and
cosmetic layout rows are not feature rows. Client/service layers and command
registries remain structural foundations rather than new capability choices.
Optional cross-cutting mechanisms can realize features without creating a plateau
for each combination. Unimplemented candidates and planned guarantees remain
visible in [coverage](feature-vp-coverage.md), [VP choices](vp-map.md) and
[roadmap](roadmap.md). This review changes no executable implementation.

The reference Cache means Redis/InMemory storage. ExternalDataCache instead
means caching provider results, potentially in a persistent DB; it does not imply
that the Cache branch implements vp-cache-data. Outbox atomicity requires the
same store as the guarded write. Current cache/queue VP designs remain open.
