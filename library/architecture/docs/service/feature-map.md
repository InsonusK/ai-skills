# Service / Application feature map

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](README.md#maintenance).

This is the intended Service/Application capability model. Common includes DomainLogic, AppLogging and the bundled TestConformance contract. The hierarchy comes from the established Service reference, with CLI added as an input interface; it is not derived from the list of implemented VPs.

## Features and dependencies

@import "./diagrams/features.mmd" {as="mermaid"}

Persistent/Cache are selectable storage kinds; engine choices are alternatives. Criticality is per task type. Inbox requires TaskBox; Outbox requires TaskBox and an outbound protocol adapter. NonCritical may use Cache or Persistent; Critical requires Persistent. CLI normally executes an action and exits; it may enqueue work for a separately running worker. Interface choice does not prescribe one process for every capability. Health and ExternalDataCache are catalog extensions; Cache storage and caching external API results remain distinct concepts.

## Reading implementation status

Implemented/Partial/Planned describe coverage of the intended capability across this catalog's variants and policies, not whether one valid application can run. Not mapped means a capability has no established catalog VP delivery; it remains in the family. Common TestConformance is still required even where coverage, mutation and report delivery have not been established. Optional refinements may map to the same feature as a foundation. See [VP-map](vp-map.md) for the exact spec/language states and source contracts.

Source hierarchy: [Service feature reference](../../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md).

## Common

| Feature | Provides | VP / refinement | Go | .NET | Python |
|---|---|---|---|---|---|
| `DomainLogic` | Application/domain behavior, invariants and command execution. | [base-plateau](../../implementation/service/spec/base-plateau.skill/base-plateau.skill.md), [base-plateau-extension](../../implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | Implemented | Implemented | Implemented |
| `AppLogging` | Application logging, with selected payload/correlation policies. | [base-plateau](../../implementation/service/spec/base-plateau.skill/base-plateau.skill.md), [vp-logging](../../implementation/service/spec/vp-logging.skill/vp-logging.skill.md) | Implemented | Implemented | Implemented |
| `TestConformance` | Bundled behavior, coverage, mutation and reporting contract. | Not mapped | Not mapped | Not mapped | Not mapped |
| `CucumberTest` | Executable behavior/conformance scenarios. | Not mapped | Not mapped | Not mapped | Not mapped |
| `CodeCoverageTest` | Measure code exercised by the conformance tests. | Not mapped | Not mapped | Not mapped | Not mapped |
| `MutationTest` | Check that tests detect behavior changes. | Not mapped | Not mapped | Not mapped | Not mapped |
| `TestReports` | Publish readable behavior, coverage and mutation reports. | Not mapped | Not mapped | Not mapped | Not mapped |

## Variable capabilities

| Feature | Provides | VP / refinement | Go | .NET | Python |
|---|---|---|---|---|---|
| `Inbound` | Application input interfaces. | [vp-http-api](../../implementation/service/spec/vp-http-api.skill/vp-http-api.skill.md), [vp-grpc-api](../../implementation/service/spec/vp-grpc-api.skill/vp-grpc-api.skill.md), [vp-cli-api](../../implementation/service/spec/vp-cli-api.skill/vp-cli-api.skill.md), `planned-kafka-listener` (planned), `planned-rabbitmq-listener` (planned) | Partial | Partial | Partial |
| `InboundSync` | Synchronous request/response input interfaces. | [vp-http-api](../../implementation/service/spec/vp-http-api.skill/vp-http-api.skill.md), [vp-grpc-api](../../implementation/service/spec/vp-grpc-api.skill/vp-grpc-api.skill.md), [vp-cli-api](../../implementation/service/spec/vp-cli-api.skill/vp-cli-api.skill.md), `vp-idempotency` (planned) | Partial | Partial | Partial |
| `HttpApi` | HTTP input. | [vp-http-api](../../implementation/service/spec/vp-http-api.skill/vp-http-api.skill.md) | Implemented | Implemented | Implemented |
| `GrpcApi` | gRPC input. | [vp-grpc-api](../../implementation/service/spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | Implemented | Implemented | Implemented |
| `CliApi` | Command-line input. | [vp-cli-api](../../implementation/service/spec/vp-cli-api.skill/vp-cli-api.skill.md) | Implemented | Implemented | Implemented |
| `InboundAsync` | Asynchronous input via consumers. | `planned-kafka-listener` (planned), `planned-rabbitmq-listener` (planned) | Planned | Planned | Planned |
| `MessageConsumer` | Message-consumption capability. | `planned-kafka-listener` (planned), `planned-rabbitmq-listener` (planned) | Planned | Planned | Planned |
| `KafkaConsumer` | Kafka message input. | `planned-kafka-listener` (planned) | Planned | Planned | Planned |
| `RabbitMQConsumer` | RabbitMQ message input. | `planned-rabbitmq-listener` (planned) | Planned | Planned | Planned |
| `Inbox` | Inbox processing over the service work queue. | `planned-inbox` (planned) | Planned | Planned | Planned |
| `Storage` | Storage capability, persistent and/or cache. | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md), `vp-sqlite` (planned) | Partial | Partial | Partial |
| `Persistent` | Persistent storage. | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md), `vp-sqlite` (planned), [vp-unit-of-work](../../implementation/service/spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md), [vp-row-version](../../implementation/service/spec/vp-row-version.skill/vp-row-version.skill.md), [vp-external-id](../../implementation/service/spec/vp-external-id.skill/vp-external-id.skill.md), `vp-edit-timestamp` (planned) | Partial | Partial | Partial |
| `PostgreSQL` | PostgreSQL persistent-store realization. | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md) | Implemented | Implemented | Implemented |
| `SQLite` | SQLite persistent-store realization. | `vp-sqlite` (planned) | Planned | Planned | Planned |
| `Cache` | Cache storage, independently selectable with persistent storage. | Not mapped | Not mapped | Not mapped | Not mapped |
| `Redis` | Redis cache-store realization. | Not mapped | Not mapped | Not mapped | Not mapped |
| `InMemory` | In-process cache-store realization. | Not mapped | Not mapped | Not mapped | Not mapped |
| `TaskBox` | Tasks stored now and executed later by a worker. | `planned-taskbox` (planned) | Planned | Planned | Planned |
| `NonCritical` | Task types allowed in cache or persistent storage. | `planned-taskbox` (planned) | Planned | Planned | Planned |
| `Critical` | Task types requiring persistent storage. | `planned-taskbox` (planned) | Planned | Planned | Planned |
| `Outbound` | External calls and buffered dispatch. | [vp-http-client](../../implementation/service/spec/vp-http-client.skill/vp-http-client.skill.md), [vp-grpc-client](../../implementation/service/spec/vp-grpc-client.skill/vp-grpc-client.skill.md), `planned-kafka-producer` (planned), `planned-rabbitmq-producer` (planned), `planned-outbox` (planned) | Partial | Partial | Partial |
| `OutboundSync` | Direct external calls, including broker publication APIs. | [vp-http-client](../../implementation/service/spec/vp-http-client.skill/vp-http-client.skill.md), [vp-grpc-client](../../implementation/service/spec/vp-grpc-client.skill/vp-grpc-client.skill.md), [vp-client-retry](../../implementation/service/spec/vp-client-retry.skill/vp-client-retry.skill.md), `planned-kafka-producer` (planned), `planned-rabbitmq-producer` (planned) | Partial | Partial | Partial |
| `HttpClient` | Direct external HTTP API calls. | [vp-http-client](../../implementation/service/spec/vp-http-client.skill/vp-http-client.skill.md) | Implemented | Implemented | Implemented |
| `GrpcClient` | Direct external gRPC API calls. | [vp-grpc-client](../../implementation/service/spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | Implemented | Implemented | Implemented |
| `KafkaProducer` | Direct Kafka publication calls. | `planned-kafka-producer` (planned) | Planned | Planned | Planned |
| `RabbitMQProducer` | Direct RabbitMQ publication calls. | `planned-rabbitmq-producer` (planned) | Planned | Planned | Planned |
| `Outbox` | Outbound calls buffered as TaskBox tasks. | `planned-outbox` (planned) | Planned | Planned | Planned |
| `Metric` | Application/management metrics. | `planned-metrics` (planned) | Planned | Planned | Planned |
| `Health` | Liveness/readiness for a long-running execution context. | [vp-health](../../implementation/service/spec/vp-health.skill/vp-health.skill.md) | Implemented | Implemented | Implemented |
| `ExternalDataCache` | Cache selected external API results. | `vp-cache-data` (planned) | Planned | Planned | Planned |

## Coverage boundaries

- The full TestConformance pipeline is an explicit delivery gap; sample BDD files alone do not prove coverage, mutation or report delivery.
- Storage currently has PostgreSQL plus planned SQLite; Redis/InMemory cache-store VP mappings are not established. An in-memory test fake is not a cache contract.
- PostgreSQL policies for transactions, row versions, identity and timestamps are refinements, not alternative engines; SQLite compatibility is not assumed.
- Broker adapters, TaskBox, Inbox, Outbox and metrics remain planned. The Outbox guarantee depends on sharing the guarded write's store.
- ExternalDataCache composition remains unresolved under the prohibition on service-to-service calls.

The [source model](catalog.json) retains detailed evidence and coverage notes. The [backlog queue](backlog/README.md#queue) records remaining work and its order.
