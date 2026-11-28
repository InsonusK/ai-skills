# Roadmap and realization status

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](catalog.md#maintenance).

This is the current integration catalog, not a claim that all changes are already
published in master. Implemented means a stack skill and its runnable example
exist; it is not a fresh runtime test report or proof of every VP combination.
`—` means no current realization. Existing historical catalogs are not counted.
Execution numbers from the former README were development sequence labels, not
prerequisite edges or a promised schedule.

## Current realization matrix

| Contract | Catalog state | Go | .NET | Python |
|---|---|---|---|---|
| [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | implemented | [implemented](../go/base-plateau-in-go.skill/base-plateau-in-go.skill.md) | [implemented](../dotnet/base-plateau-in-dotnet.skill/base-plateau-in-dotnet.skill.md) | [implemented](../python/base-plateau-in-python.skill/base-plateau-in-python.skill.md) |
| [base-plateau-extension](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | implemented | [implemented](../go/base-plateau-extension-in-go.skill/base-plateau-extension-in-go.skill.md) | [implemented](../dotnet/base-plateau-extension-in-dotnet.skill/base-plateau-extension-in-dotnet.skill.md) | [implemented](../python/base-plateau-extension-in-python.skill/base-plateau-extension-in-python.skill.md) |
| [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | implemented | [implemented](../go/vp-http-api-in-go.skill/vp-http-api-in-go.skill.md) | [implemented](../dotnet/vp-http-api-in-dotnet.skill/vp-http-api-in-dotnet.skill.md) | [implemented](../python/vp-http-api-in-python.skill/vp-http-api-in-python.skill.md) |
| [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | implemented | [implemented](../go/vp-grpc-api-in-go.skill/vp-grpc-api-in-go.skill.md) | [implemented](../dotnet/vp-grpc-api-in-dotnet.skill/vp-grpc-api-in-dotnet.skill.md) | [implemented](../python/vp-grpc-api-in-python.skill/vp-grpc-api-in-python.skill.md) |
| [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md) | implemented | [implemented](../go/vp-cli-api-in-go.skill/vp-cli-api-in-go.skill.md) | [implemented](../dotnet/vp-cli-api-in-dotnet.skill/vp-cli-api-in-dotnet.skill.md) | [implemented](../python/vp-cli-api-in-python.skill/vp-cli-api-in-python.skill.md) |
| [vp-health](../spec/vp-health.skill/vp-health.skill.md) | implemented | [implemented](../go/vp-health-in-go.skill/vp-health-in-go.skill.md) | [implemented](../dotnet/vp-health-in-dotnet.skill/vp-health-in-dotnet.skill.md) | [implemented](../python/vp-health-in-python.skill/vp-health-in-python.skill.md) |
| [vp-logging](../spec/vp-logging.skill/vp-logging.skill.md) | implemented | [implemented](../go/vp-logging-in-go.skill/vp-logging-in-go.skill.md) | [implemented](../dotnet/vp-logging-in-dotnet.skill/vp-logging-in-dotnet.skill.md) | [implemented](../python/vp-logging-in-python.skill/vp-logging-in-python.skill.md) |
| [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md) | implemented | [implemented](../go/vp-http-client-in-go.skill/vp-http-client-in-go.skill.md) | [implemented](../dotnet/vp-http-client-in-dotnet.skill/vp-http-client-in-dotnet.skill.md) | [implemented](../python/vp-http-client-in-python.skill/vp-http-client-in-python.skill.md) |
| [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | implemented | [implemented](../go/vp-grpc-client-in-go.skill/vp-grpc-client-in-go.skill.md) | [implemented](../dotnet/vp-grpc-client-in-dotnet.skill/vp-grpc-client-in-dotnet.skill.md) | [implemented](../python/vp-grpc-client-in-python.skill/vp-grpc-client-in-python.skill.md) |
| [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md) | implemented | [implemented](../go/vp-client-retry-in-go.skill/vp-client-retry-in-go.skill.md) | [implemented](../dotnet/vp-client-retry-in-dotnet.skill/vp-client-retry-in-dotnet.skill.md) | [implemented](../python/vp-client-retry-in-python.skill/vp-client-retry-in-python.skill.md) |
| [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | implemented | [implemented](../go/vp-postgres-in-go.skill/vp-postgres-in-go.skill.md) | [implemented](../dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | [implemented](../python/vp-postgres-in-python.skill/vp-postgres-in-python.skill.md) |
| [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | implemented | [implemented](../go/vp-unit-of-work-in-go.skill/vp-unit-of-work-in-go.skill.md) | [implemented](../dotnet/vp-unit-of-work-in-dotnet.skill/vp-unit-of-work-in-dotnet.skill.md) | [implemented](../python/vp-unit-of-work-in-python.skill/vp-unit-of-work-in-python.skill.md) |
| [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | implemented | [implemented](../go/vp-row-version-in-go.skill/vp-row-version-in-go.skill.md) | [implemented](../dotnet/vp-row-version-in-dotnet.skill/vp-row-version-in-dotnet.skill.md) | [implemented](../python/vp-row-version-in-python.skill/vp-row-version-in-python.skill.md) |
| [vp-external-id](../spec/vp-external-id.skill/vp-external-id.skill.md) | spec only | — | — | — |

## Planned work

| Choice | Scope / retained constraint | Next decision | Evidence |
|---|---|---|---|
| `vp-edit-timestamp` — Edit timestamps | Table classification and exact mechanism remain planned. | No current spec; timestamp semantics and clock/ownership contract remain open. | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `vp-idempotency` — Stored-answer idempotency | Distinct from external row identity; exact transaction/key policy remains planned. | Transport coverage, key lifetime and transaction boundary need a VP contract. | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `planned-taskbox` — TaskBox | Requires Storage (persistent and/or cache). Critical task types require Persistent; NonCritical task types may use either store. Criticality is per task type, and workers require a suitable execution lifetime. | Stable VP name, claim/UoW integration and packaging remain open. | [source 1](../agent/design-rethink/wave-3/roadmap-source.md#library-candidates), [source 2](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#what-each-part-means) |
| `planned-inbox` — Inbox | Inbox requires TaskBox according to the Service feature reference; transaction/claim guarantees remain open. | Stable VP name and processing/claim transaction contract remain open. | [source 1](../agent/design-rethink/wave-3/roadmap-source.md#status), [source 2](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#feature-diagram) |
| `planned-outbox` — Outbox | Outbox requires TaskBox and an OutboundSync protocol adapter. Guarded-write atomicity requires the same store; cache-backed and persistent-backed guarantees cannot be freely interchanged. | Stable VP name, publication/claim transaction and delivery contract remain open. | [source 1](../agent/design-rethink/wave-3/roadmap-source.md#status), [source 2](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#two-things-this-baseline-exists-to-prevent) |
| `vp-sqlite` — SQLite persistence | Planned replacement store; not limited to CLI. Existing DB VPs are not automatically proven compatible. The DB file is not shared between pods and needs a volume to survive container restart. | Driver/migration design, limits and compatibility of higher DB VPs remain open. | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `vp-cache-data` — External data cache | Requires DB/client capabilities; earlier wrapper-service shape conflicts with current no-service-to-service rule. Cacheable methods, TTL and stale-answer behavior are application decisions; the VP supplies a mechanism. | Composition, key/expiry defaults and stale-data behavior remain unresolved. | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `planned-kafka-listener` — Kafka listener | Listed by application type but absent from the old execution steps. | Stable VP name and service/CLI lifecycle constraints remain open. | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `planned-rabbitmq-listener` — RabbitMQ listener | Listed by application type but absent from the old execution steps. | Stable VP name and service/CLI lifecycle constraints remain open. | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `planned-kafka-producer` — Kafka producer | Listed by application type; does not imply Outbox or TaskBox. | Stable VP name, service adapter and publication guarantees remain open. | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `planned-rabbitmq-producer` — RabbitMQ producer | Listed by application type; does not imply Outbox or TaskBox. | Stable VP name, service adapter and publication guarantees remain open. | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `planned-metrics` — Management metrics | Mentioned by health Scope but no current spec, realization or stable VP name. | Metric API, stable VP name and dependency on management hosting versus health remain open. | [source](../spec/vp-health.skill/vp-health.skill.md#scope) |

## Open questions

- Kafka/RabbitMQ CLI applicability is an allowance in the old application-type roadmap, not a lifecycle design or implementation.
- Metrics is mentioned by the health scope but missing from the old execution roadmap and layout overlays; its placement is planned management hosting.
- The attach rule is under review; allowlists describe current examples and are not proof of universal composition compatibility.
- Cross-module integration reuse and provider configuration remain in the client-organization backlog; the maps do not settle them.
- Common includes the intended TestConformance bundle. Existing sample scenarios do not prove coverage, mutation and report delivery; this remains an explicit catalog coverage gap.
- Redis/InMemory cache-store capabilities are retained from the feature reference but lack a current catalog VP mapping. They are distinct from external-data caching.
- vp-unit-of-work: Accepted 2026-10-17: add Go in-process notifications (the MediatR counterpart) that join the command unit of work; the current Go catalog does not yet deliver notification dispatch. This is pending work within the command/transaction capability, not an invented standalone VP.
- vp-external-id: CLI applicability is not declared in this spec although PostgreSQL table classification also covers CLI; confirm before adding CLI support.

Implementation/review tasks stay in the [backlog](../README.md#backlog). Architecture choices and their rejected variants stay in the [decision index](decisions.md).
