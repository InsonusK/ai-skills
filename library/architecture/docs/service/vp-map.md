# Service / Application VP map

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](README.md#maintenance).

A VP records an architectural choice and its guarantees. Foundations describe mandatory composition structure. Planned keys are not fabricated implementation links. Applicability is declared separately from readiness: a planned language realization is still applicable. Spec and per-stack status are explicit reviewed records inherited from the catalog baseline; file existence only validates their references and never marks a new implementation complete automatically.

## Status

| VP | Features / refinements | Applicable stacks | Spec | Go | .NET | Python |
|---|---|---|---|---|---|---|
| [base-plateau](../../spec/base-plateau.skill/base-plateau.skill.md) | DomainLogic, AppLogging | go, dotnet, python | [Implemented](../../spec/base-plateau.skill/base-plateau.skill.md) | [Implemented](../../go/base-plateau-in-go.skill/base-plateau-in-go.skill.md) | [Implemented](../../dotnet/base-plateau-in-dotnet.skill/base-plateau-in-dotnet.skill.md) | [Implemented](../../python/base-plateau-in-python.skill/base-plateau-in-python.skill.md) |
| [base-plateau-extension](../../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | DomainLogic | go, dotnet, python | [Implemented](../../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | [Implemented](../../go/base-plateau-extension-in-go.skill/base-plateau-extension-in-go.skill.md) | [Implemented](../../dotnet/base-plateau-extension-in-dotnet.skill/base-plateau-extension-in-dotnet.skill.md) | [Implemented](../../python/base-plateau-extension-in-python.skill/base-plateau-extension-in-python.skill.md) |
| [vp-http-api](../../spec/vp-http-api.skill/vp-http-api.skill.md) | Inbound, InboundSync, HttpApi | go, dotnet, python | [Implemented](../../spec/vp-http-api.skill/vp-http-api.skill.md) | [Implemented](../../go/vp-http-api-in-go.skill/vp-http-api-in-go.skill.md) | [Implemented](../../dotnet/vp-http-api-in-dotnet.skill/vp-http-api-in-dotnet.skill.md) | [Implemented](../../python/vp-http-api-in-python.skill/vp-http-api-in-python.skill.md) |
| [vp-grpc-api](../../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | Inbound, InboundSync, GrpcApi | go, dotnet, python | [Implemented](../../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | [Implemented](../../go/vp-grpc-api-in-go.skill/vp-grpc-api-in-go.skill.md) | [Implemented](../../dotnet/vp-grpc-api-in-dotnet.skill/vp-grpc-api-in-dotnet.skill.md) | [Implemented](../../python/vp-grpc-api-in-python.skill/vp-grpc-api-in-python.skill.md) |
| [vp-cli-api](../../spec/vp-cli-api.skill/vp-cli-api.skill.md) | Inbound, InboundSync, CliApi | go, dotnet, python | [Implemented](../../spec/vp-cli-api.skill/vp-cli-api.skill.md) | [Implemented](../../go/vp-cli-api-in-go.skill/vp-cli-api-in-go.skill.md) | [Implemented](../../dotnet/vp-cli-api-in-dotnet.skill/vp-cli-api-in-dotnet.skill.md) | [Implemented](../../python/vp-cli-api-in-python.skill/vp-cli-api-in-python.skill.md) |
| [vp-health](../../spec/vp-health.skill/vp-health.skill.md) | Health | go, dotnet, python | [Implemented](../../spec/vp-health.skill/vp-health.skill.md) | [Implemented](../../go/vp-health-in-go.skill/vp-health-in-go.skill.md) | [Implemented](../../dotnet/vp-health-in-dotnet.skill/vp-health-in-dotnet.skill.md) | [Implemented](../../python/vp-health-in-python.skill/vp-health-in-python.skill.md) |
| [vp-logging](../../spec/vp-logging.skill/vp-logging.skill.md) | AppLogging | go, dotnet, python | [Implemented](../../spec/vp-logging.skill/vp-logging.skill.md) | [Implemented](../../go/vp-logging-in-go.skill/vp-logging-in-go.skill.md) | [Implemented](../../dotnet/vp-logging-in-dotnet.skill/vp-logging-in-dotnet.skill.md) | [Implemented](../../python/vp-logging-in-python.skill/vp-logging-in-python.skill.md) |
| [vp-http-client](../../spec/vp-http-client.skill/vp-http-client.skill.md) | Outbound, OutboundSync, HttpClient | go, dotnet, python | [Implemented](../../spec/vp-http-client.skill/vp-http-client.skill.md) | [Implemented](../../go/vp-http-client-in-go.skill/vp-http-client-in-go.skill.md) | [Implemented](../../dotnet/vp-http-client-in-dotnet.skill/vp-http-client-in-dotnet.skill.md) | [Implemented](../../python/vp-http-client-in-python.skill/vp-http-client-in-python.skill.md) |
| [vp-grpc-client](../../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | Outbound, OutboundSync, GrpcClient | go, dotnet, python | [Implemented](../../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | [Implemented](../../go/vp-grpc-client-in-go.skill/vp-grpc-client-in-go.skill.md) | [Implemented](../../dotnet/vp-grpc-client-in-dotnet.skill/vp-grpc-client-in-dotnet.skill.md) | [Implemented](../../python/vp-grpc-client-in-python.skill/vp-grpc-client-in-python.skill.md) |
| [vp-client-retry](../../spec/vp-client-retry.skill/vp-client-retry.skill.md) | OutboundSync | go, dotnet, python | [Implemented](../../spec/vp-client-retry.skill/vp-client-retry.skill.md) | [Implemented](../../go/vp-client-retry-in-go.skill/vp-client-retry-in-go.skill.md) | [Implemented](../../dotnet/vp-client-retry-in-dotnet.skill/vp-client-retry-in-dotnet.skill.md) | [Implemented](../../python/vp-client-retry-in-python.skill/vp-client-retry-in-python.skill.md) |
| [vp-postgres](../../spec/vp-postgres.skill/vp-postgres.skill.md) | Storage, Persistent, PostgreSQL | go, dotnet, python | [Implemented](../../spec/vp-postgres.skill/vp-postgres.skill.md) | [Implemented](../../go/vp-postgres-in-go.skill/vp-postgres-in-go.skill.md) | [Implemented](../../dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | [Implemented](../../python/vp-postgres-in-python.skill/vp-postgres-in-python.skill.md) |
| [vp-unit-of-work](../../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | Persistent | go, dotnet, python | [Implemented](../../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | [Implemented](../../go/vp-unit-of-work-in-go.skill/vp-unit-of-work-in-go.skill.md) | [Implemented](../../dotnet/vp-unit-of-work-in-dotnet.skill/vp-unit-of-work-in-dotnet.skill.md) | [Implemented](../../python/vp-unit-of-work-in-python.skill/vp-unit-of-work-in-python.skill.md) |
| [vp-row-version](../../spec/vp-row-version.skill/vp-row-version.skill.md) | Persistent | go, dotnet, python | [Implemented](../../spec/vp-row-version.skill/vp-row-version.skill.md) | [Implemented](../../go/vp-row-version-in-go.skill/vp-row-version-in-go.skill.md) | [Implemented](../../dotnet/vp-row-version-in-dotnet.skill/vp-row-version-in-dotnet.skill.md) | [Implemented](../../python/vp-row-version-in-python.skill/vp-row-version-in-python.skill.md) |
| [vp-external-id](../../spec/vp-external-id.skill/vp-external-id.skill.md) | Persistent | go, dotnet, python | [Implemented](../../spec/vp-external-id.skill/vp-external-id.skill.md) | Planned | Planned | Planned |
| `vp-edit-timestamp` (planned) | Persistent | go, dotnet, python | Planned | Planned | Planned | Planned |
| `vp-idempotency` (planned) | InboundSync | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-taskbox` (planned) | TaskBox, NonCritical, Critical | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-inbox` (planned) | Inbox | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-outbox` (planned) | Outbound, Outbox | go, dotnet, python | Planned | Planned | Planned | Planned |
| `vp-sqlite` (planned) | Storage, Persistent, SQLite | go, dotnet, python | Planned | Planned | Planned | Planned |
| `vp-cache-data` (planned) | ExternalDataCache | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-kafka-listener` (planned) | Inbound, InboundAsync, MessageConsumer, KafkaConsumer | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-rabbitmq-listener` (planned) | Inbound, InboundAsync, MessageConsumer, RabbitMQConsumer | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-kafka-producer` (planned) | Outbound, OutboundSync, KafkaProducer | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-rabbitmq-producer` (planned) | Outbound, OutboundSync, RabbitMQProducer | go, dotnet, python | Planned | Planned | Planned | Planned |
| `planned-metrics` (planned) | Metric | go, dotnet, python | Planned | Planned | Planned | Planned |

## Choice contracts

| VP | Question / choices | Constraint |
|---|---|---|
| [base-plateau](../../spec/base-plateau.skill/base-plateau.skill.md) | What is the smallest executable family member? One startup command, no external integration | Mandatory base; real API entries replace Startup. |
| [base-plateau-extension](../../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | Where can capabilities join the application? Command registry, ordered middleware, entries and composition root | Mandatory composition contract, not a selectable transport or sample access VP. |
| [vp-http-api](../../spec/vp-http-api.skill/vp-http-api.skill.md) | Which HTTP contract form is served? OpenAPI JSON; HTTP form of a proto contract, with co-hosted gRPC | Optional entry; proto mode has a conditional gRPC prerequisite. |
| [vp-grpc-api](../../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | Expose unary gRPC commands? Absent; gRPC entry | Optional service entry; streaming is outside current scope. |
| [vp-cli-api](../../spec/vp-cli-api.skill/vp-cli-api.skill.md) | Expose a one-shot command-line interface? Absent; CLI entry | Optional CLI entry; interactive shells and long-running CLI daemons are outside scope. |
| [vp-health](../../spec/vp-health.skill/vp-health.skill.md) | How does the orchestrator probe a long-running service? Management health for long-running service; No probes for one-shot application | Required when deployed as a long-running service; not part of the startup-only common baseline. |
| [vp-logging](../../spec/vp-logging.skill/vp-logging.skill.md) | Include masked payloads in logs? Base handler drops payload; Attach payload logging | Does not require any particular entry/client transport. |
| [vp-http-client](../../spec/vp-http-client.skill/vp-http-client.skill.md) | Call an external HTTP JSON API? Absent; HTTP client with adapting service | Entity-focused partial contract coverage; service owns Domain Model mapping. |
| [vp-grpc-client](../../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | Call an external gRPC API? Absent; gRPC client with adapting service | Equivalent transport swaps preserve service/DTO/outcome contracts. |
| [vp-client-retry](../../spec/vp-client-retry.skill/vp-client-retry.skill.md) | Repeat unavailable external API calls? No retry middleware; Per-API retry middleware | Requires at least one supported client; policy is per operation/API. |
| [vp-postgres](../../spec/vp-postgres.skill/vp-postgres.skill.md) | Persist application data in PostgreSQL? Absent/in-process data; PostgreSQL repository | Rows-form repositories in Go/Python; entities-form in .NET; classify every table. |
| [vp-unit-of-work](../../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | Make command writes atomic in one database? No command unit of work; Command transaction middleware | DB capability required; current realizations use PostgreSQL; external calls are not rolled back. |
| [vp-row-version](../../spec/vp-row-version.skill/vp-row-version.skill.md) | Can this table change after creation? Immutable table: no version; Mutable table: row version | Per-table choice over PostgreSQL; independent of identity source. |
| [vp-external-id](../../spec/vp-external-id.skill/vp-external-id.skill.md) | Who assigns this table row identity? Service-assigned bigint; Caller-assigned UUID v7 | Per-table choice over PostgreSQL; a duplicate ID is conflict, not stored-answer idempotency. |
| `vp-edit-timestamp` (planned) | Which table timestamps should be kept? Absent; Timestamp metadata | Table classification and exact mechanism remain planned. |
| `vp-idempotency` (planned) | How should a repeated request be answered? Normal execution; Idempotency-key lookup and stored answer | Distinct from external row identity; exact transaction/key policy remains planned. |
| `planned-taskbox` (planned) | How should durable deferred tasks be executed? Absent; TaskBox capability | Requires Storage (persistent and/or cache). Critical task types require Persistent; NonCritical task types may use either store. Criticality is per task type, and workers require a suitable execution lifetime. |
| `planned-inbox` (planned) | How should incoming work be persisted and deduplicated? Absent; Inbox capability | Inbox requires TaskBox according to the Service feature reference; transaction/claim guarantees remain open. |
| `planned-outbox` (planned) | How should outgoing work be delivered reliably? Absent; Outbox capability | Outbox requires TaskBox and an OutboundSync protocol adapter. Guarded-write atomicity requires the same store; cache-backed and persistent-backed guarantees cannot be freely interchanged. |
| `vp-sqlite` (planned) | Use SQLite instead of the PostgreSQL own-store realization? PostgreSQL; SQLite where deployment constraints fit | Planned replacement store; not limited to CLI. Existing DB VPs are not automatically proven compatible. The DB file is not shared between pods and needs a volume to survive container restart. |
| `vp-cache-data` (planned) | Which external results should be cached? No cache; Per-method cache policy and mechanism | Requires DB/client capabilities; earlier wrapper-service shape conflicts with current no-service-to-service rule. Cacheable methods, TTL and stale-answer behavior are application decisions; the VP supplies a mechanism. |
| `planned-kafka-listener` (planned) | Receive commands through Kafka? Absent; Kafka inbound | Listed by application type but absent from the old execution steps. |
| `planned-rabbitmq-listener` (planned) | Receive commands through RabbitMQ? Absent; RabbitMQ inbound | Listed by application type but absent from the old execution steps. |
| `planned-kafka-producer` (planned) | Publish messages through Kafka? Absent; Kafka outbound | Listed by application type; does not imply Outbox or TaskBox. |
| `planned-rabbitmq-producer` (planned) | Publish messages through RabbitMQ? Absent; RabbitMQ outbound | Listed by application type; does not imply Outbox or TaskBox. |
| `planned-metrics` (planned) | Publish application metrics? Absent; Metrics capability | Mentioned by health Scope but no current spec, realization or stable VP name. |

## Planned work

- [vp-edit-timestamp](backlog/edit-timestamp-delivery.md): No current spec; timestamp semantics and clock/ownership contract remain open.
- [vp-idempotency](backlog/idempotency-delivery.md): Transport coverage, key lifetime and transaction boundary need a VP contract.
- [planned-taskbox](backlog/taskbox-delivery.md): Stable VP name, claim/UoW integration and packaging remain open.
- [planned-inbox](backlog/inbox-delivery.md): Stable VP name and processing/claim transaction contract remain open.
- [planned-outbox](backlog/outbox-delivery.md): Stable VP name, publication/claim transaction and delivery contract remain open.
- [vp-sqlite](backlog/sqlite-delivery.md): Driver/migration design, limits and compatibility of higher DB VPs remain open.
- [vp-cache-data](backlog/cache-data-delivery.md): Composition, key/expiry defaults and stale-data behavior remain unresolved.
- [planned-kafka-listener](backlog/kafka-listener-delivery.md): Stable VP name and service/CLI lifecycle constraints remain open.
- [planned-rabbitmq-listener](backlog/rabbitmq-listener-delivery.md): Stable VP name and service/CLI lifecycle constraints remain open.
- [planned-kafka-producer](backlog/kafka-producer-delivery.md): Stable VP name, service adapter and publication guarantees remain open.
- [planned-rabbitmq-producer](backlog/rabbitmq-producer-delivery.md): Stable VP name, service adapter and publication guarantees remain open.
- [planned-metrics](backlog/metrics-delivery.md): Metric API, stable VP name and dependency on management hosting versus health remain open.

[External-ID stack delivery](backlog/external-id-stack-delivery.md) owns the spec-only realization gap. [Delivery ownership and gap dispositions](backlog/planned-deliveries.json) preserves Common/test/cache task context without duplicating readiness.

## Open questions

- Kafka/RabbitMQ CLI applicability is an allowance in the old application-type roadmap, not a lifecycle design or implementation.
- Metrics is mentioned by the health scope but missing from the old execution roadmap and layout overlays; its placement is planned management hosting.
- The attach rule is under review; allowlists describe current examples and are not proof of universal composition compatibility.
- Cross-module integration reuse and provider configuration remain in the client-organization backlog; the maps do not settle them.
- Common includes the intended TestConformance bundle. Existing sample scenarios do not prove coverage, mutation and report delivery; this remains an explicit catalog coverage gap.
- Redis/InMemory cache-store capabilities are retained from the feature reference but lack a current catalog VP mapping. They are distinct from external-data caching.
- vp-unit-of-work: Accepted 2026-10-17: add Go in-process notifications (the MediatR counterpart) that join the command unit of work; the current Go catalog does not yet deliver notification dispatch. This is pending work within the command/transaction capability, not an invented standalone VP.
- vp-external-id: CLI applicability is not declared in this spec although PostgreSQL table classification also covers CLI; confirm before adding CLI support.

Read [feature-map](feature-map.md) for capability meaning/dependencies, [dependency detail](vp-dependencies.md) for typed VP constraints/example lineage, and [backlog](backlog/README.md#queue) for execution order and task context.
