# Feature-to-VP coverage

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](catalog.md#maintenance).

The [feature model](feature-map.md) defines capabilities and their relationships.
This table separately maps current/planned catalog VPs and their refinements to
those capabilities. A mapped VP is evidence of a covered part, not proof that
all children, policies or guarantees of a feature are implemented. Structural
foundations and optional refinements may map to the same feature. `—` is an
explicit admission/coverage gap, not permission to drop the feature. Current
per-stack implementation state remains in the [roadmap](roadmap.md).

| Feature | Catalog VP / refinement | Coverage and limitations |
|---|---|---|
| `DomainLogic` | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md), [base-plateau-extension](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | The base supplies domain/command structure and composition seams; the feature is broader than one sample entity. |
| `AppLogging` | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md), [vp-logging](../spec/vp-logging.skill/vp-logging.skill.md) | Base logging is present; vp-logging adds optional masked payload output to this common capability. |
| `TestConformance` | — | Required by the intended Common bundle; existing example scenarios do not prove the full coverage/mutation/report pipeline. No complete base-catalog delivery is claimed. |
| `CucumberTest` | — | Required by the intended Common bundle; existing example scenarios do not prove the full coverage/mutation/report pipeline. No complete base-catalog delivery is claimed. |
| `CodeCoverageTest` | — | Required by the intended Common bundle; existing example scenarios do not prove the full coverage/mutation/report pipeline. No complete base-catalog delivery is claimed. |
| `MutationTest` | — | Required by the intended Common bundle; existing example scenarios do not prove the full coverage/mutation/report pipeline. No complete base-catalog delivery is claimed. |
| `TestReports` | — | Required by the intended Common bundle; existing example scenarios do not prove the full coverage/mutation/report pipeline. No complete base-catalog delivery is claimed. |
| `Inbound` | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md), [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md), [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md), `planned-kafka-listener` (planned), `planned-rabbitmq-listener` (planned) | Group: select synchronous input, asynchronous input, or both; no input is required for a startup/worker-only composition. |
| `InboundSync` | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md), [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md), [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md), `vp-idempotency` (planned) | HTTP/gRPC/CLI adapters have current VPs; stored-answer idempotency is a planned input refinement, not another interface. |
| `HttpApi` | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | Current HTTP VP, including its conditional proto mode. |
| `GrpcApi` | [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | Current unary gRPC VP. |
| `CliApi` | [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md) | Current one-action CLI VP; interface selection is separate from worker/process lifecycle. |
| `InboundAsync` | `planned-kafka-listener` (planned), `planned-rabbitmq-listener` (planned) | Consumer implementations remain planned. |
| `MessageConsumer` | `planned-kafka-listener` (planned), `planned-rabbitmq-listener` (planned) | Consumer protocols realize the group; Inbox is an optional refinement. |
| `KafkaConsumer` | `planned-kafka-listener` (planned) | Planned; CLI/worker lifecycle and delivery guarantees remain open. |
| `RabbitMQConsumer` | `planned-rabbitmq-listener` (planned) | Planned; CLI/worker lifecycle and delivery guarantees remain open. |
| `Inbox` | `planned-inbox` (planned) | Planned; the feature requires TaskBox, while storage/claim transaction details remain open. |
| `Storage` | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md), `vp-sqlite` (planned) | Existing/planned DB VPs cover the persistent branch only; they do not cover every Storage kind. |
| `Persistent` | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md), `vp-sqlite` (planned), [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md), [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md), [vp-external-id](../spec/vp-external-id.skill/vp-external-id.skill.md), `vp-edit-timestamp` (planned) | PostgreSQL is current; SQLite is planned. UoW, row versions, identity and edit timestamps refine storage semantics; they are not alternative engines. |
| `PostgreSQL` | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | Current own-store VP; table-specific policies attach through their own VPs. |
| `SQLite` | `vp-sqlite` (planned) | Planned; compatibility of higher DB VPs remains unproven. |
| `Cache` | — | Redis/InMemory storage is not vp-cache-data: that VP caches external API results and may use a DB. Cache-store VP admission/realization remains a gap. |
| `Redis` | — | Reference capability; no current catalog VP mapping is established. |
| `InMemory` | — | An in-memory fake or sample list is not evidence of the cache-store contract. |
| `TaskBox` | `planned-taskbox` (planned) | Planned; Storage is required and criticality is selected per task type. CLI enqueueing does not run a worker automatically. |
| `NonCritical` | `planned-taskbox` (planned) | Per-task-type property; can coexist with Critical task types in the same service. |
| `Critical` | `planned-taskbox` (planned) | Per-task-type property; a Critical task must use Persistent storage. |
| `Outbound` | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md), [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md), `planned-kafka-producer` (planned), `planned-rabbitmq-producer` (planned), `planned-outbox` (planned) | Group: direct calls, buffered Outbox dispatch, or both. |
| `OutboundSync` | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md), [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md), [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md), `planned-kafka-producer` (planned), `planned-rabbitmq-producer` (planned) | Protocol adapters realize calls; retry is an optional HTTP/gRPC-client refinement. Buffering in Outbox provides asynchronous dispatch, not the broker protocol itself. |
| `HttpClient` | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md) | Current entity-focused logical client plus system-adapting service. |
| `GrpcClient` | [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | Current unary logical client plus system-adapting service. |
| `KafkaProducer` | `planned-kafka-producer` (planned) | Planned adapter; protocol alone does not imply an Outbox. |
| `RabbitMQProducer` | `planned-rabbitmq-producer` (planned) | Planned adapter; protocol alone does not imply an Outbox. |
| `Outbox` | `planned-outbox` (planned) | Requires TaskBox and OutboundSync. Atomic delivery guarantees depend on using the same store as the guarded write; no current realization is implied. |
| `Metric` | `planned-metrics` (planned) | Reference stub; management hosting and dependency on health remain open. |
| `Health` | [vp-health](../spec/vp-health.skill/vp-health.skill.md) | Catalog extension: conditional on long-running hosting, not a CLI requirement. |
| `ExternalDataCache` | `vp-cache-data` (planned) | Catalog extension: not the Cache store kind. Composition under the no-service-to-service rule is unresolved. |

The Common testing contract is described by [solution-conformance-testing](../../testing/core/solution-conformance-testing.skill/solution-conformance-testing.skill.md). This catalog has not established delivery of the full bundle merely by shipping sample feature files. No Redis/InMemory VP is invented to fill an empty cell.
