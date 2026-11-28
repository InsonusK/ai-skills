# Feature map

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](catalog.md#maintenance).

A feature is an application capability. A VP records an architectural choice
that realizes it; one VP may realize several features. Common means required by
the actual startup-only base, not by every deployed web-service shape. Optional
features may become mandatory in a context (for example probes for a long-running
service). This classification documents current contracts, not new product policy.

## Concrete baseline

Without optional VPs the application runs one startup command, reports its result
and exits. It has command/domain code, basic logging, error kinds, the entry runner
and the composition root; no external store, API client or listener is required.
The exact baseline example locations used to check that claim are:

- **go**: [cmd/todo/main.go](../go/base-plateau-in-go.skill/examples/cmd/todo/main.go), [internal/command](../go/base-plateau-in-go.skill/examples/internal/command), [internal/domain/entity](../go/base-plateau-in-go.skill/examples/internal/domain/entity), [internal/api/startup](../go/base-plateau-in-go.skill/examples/internal/api/startup), [internal/api/core/entry](../go/base-plateau-in-go.skill/examples/internal/api/core/entry).
- **python**: [src/todo/main.py](../python/base-plateau-in-python.skill/examples/src/todo/main.py), [src/todo/command](../python/base-plateau-in-python.skill/examples/src/todo/command), [src/todo/domain/entity](../python/base-plateau-in-python.skill/examples/src/todo/domain/entity), [src/todo/api/startup](../python/base-plateau-in-python.skill/examples/src/todo/api/startup), [src/todo/api/core/entry](../python/base-plateau-in-python.skill/examples/src/todo/api/core/entry).
- **dotnet**: [src/App/App.Host/Program.cs](../dotnet/base-plateau-in-dotnet.skill/examples/src/App/App.Host/Program.cs), [src/Modules/Todo/Todo.Commands](../dotnet/base-plateau-in-dotnet.skill/examples/src/Modules/Todo/Todo.Commands), [src/Modules/Todo/Todo.Application](../dotnet/base-plateau-in-dotnet.skill/examples/src/Modules/Todo/Todo.Application), [src/Modules/Todo/Todo.Domain](../dotnet/base-plateau-in-dotnet.skill/examples/src/Modules/Todo/Todo.Domain), [src/App/App.Host/Api/Startup](../dotnet/base-plateau-in-dotnet.skill/examples/src/App/App.Host/Api/Startup), [src/App/App.Host/Api/Core/Entry](../dotnet/base-plateau-in-dotnet.skill/examples/src/App/App.Host/Api/Core/Entry).

## Capability tree

Every edge is mandatory or optional; selecting a child implies its parent.
The diagram groups areas visually without inventing additional selectable features.
The startup entry is replaced by a selected real entry. HTTP and gRPC can coexist;
the tree introduces no global exclusive choice between transports.

@import "./diagrams/features.mmd" {as="mermaid"}

## Features

| Feature | Meaning | IsCommon | Application types | Realizing choice | State | Evidence |
|---|---|---|---|---|---|---|
| `command-execution` — Command execution | One command contract, handlers and startup dispatch. | Yes | service, cli | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | implemented | [source](../spec/base-plateau.skill/base-plateau.skill.md#use-the-common-command-handler-contract) |
| `domain-model` — Domain behavior | Entities and public APIs preserve application invariants. | Yes | service, cli | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | implemented | [source](../spec/base-plateau.skill/base-plateau.skill.md#build-the-base-on-app-layers) |
| `error-kinds` — Application error kinds | Rejected input, conflict, unavailable and unexpected failure remain distinct. | Yes | service, cli | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | implemented | [source](../spec/base-plateau.skill/base-plateau.skill.md#errors-carry-a-kind-of-error-kinds) |
| `basic-logging` — Basic logging | One logger, command records and a dropped payload in the base handler. | Yes | service, cli | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | implemented | [source](../spec/base-plateau.skill/base-plateau.skill.md#log-through-one-handler-data-only-masked) |
| `entry-runner` — Entry lifecycle | Run the startup entry, report its result and exit; coordinate selected entries. | Yes | service, cli | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | implemented | [source](../spec/base-plateau.skill/base-plateau.skill.md#run-every-entry-point-through-one-runner) |
| `composition` — Composition and extension seams | Construct implementations and register commands, entries and middleware in one root. | Yes | service, cli | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md), [base-plateau-extension](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | implemented | [source](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md#core-principle) |
| `http-entry` — HTTP API | Versioned HTTP routes map transport input to commands and publish a contract. | No | service | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | implemented | [source](../spec/vp-http-api.skill/vp-http-api.skill.md#goal) |
| `grpc-entry` — gRPC API | Unary gRPC entry, generated contract code and normalized application outcomes. | No | service | [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | implemented | [source](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md#goal) |
| `cli-entry` — CLI API | Resource/action command line, one command per invocation. | No | cli | [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md) | implemented | [source](../spec/vp-cli-api.skill/vp-cli-api.skill.md#goal) |
| `health` — Management health | Liveness/readiness on a separate management port. | No | service | [vp-health](../spec/vp-health.skill/vp-health.skill.md) | implemented | [source](../spec/vp-health.skill/vp-health.skill.md#goal) |
| `payload-logging` — Masked payload logging | Replace the base log handler with masked, bounded payload output. | No | service, cli | [vp-logging](../spec/vp-logging.skill/vp-logging.skill.md) | implemented | [source](../spec/vp-logging.skill/vp-logging.skill.md#goal) |
| `http-calls` — HTTP API calls | Call selected provider operations and return logical API DTOs to an adapting service. | No | service, cli | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md) | implemented | [source](../spec/vp-http-client.skill/vp-http-client.skill.md#goal) |
| `grpc-calls` — gRPC API calls | Call selected unary provider methods over a generated stub and return logical API DTOs. | No | service, cli | [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | implemented | [source](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md#goal) |
| `client-retry` — Safe call retry | Repeat only safe marked calls that ended unavailable. | No | service, cli | [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md) | implemented | [source](../spec/vp-client-retry.skill/vp-client-retry.skill.md#goal) |
| `persistent-data` — PostgreSQL persistence | Repositories, named specifications, migrations and readiness for own data. | No | service, cli | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | implemented | [source](../spec/vp-postgres.skill/vp-postgres.skill.md#goal) |
| `command-transaction` — Command transaction | One local transaction for writes of the outer command and its nested work. | No | service, cli | [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | implemented | [source](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md#goal) |
| `row-version` — Concurrent-write protection | Compare an opaque engine-managed row version in the write. | No | service, cli | [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | implemented | [source](../spec/vp-row-version.skill/vp-row-version.skill.md#goal) |
| `external-identity` — Caller-assigned identity | Use and validate the caller UUID v7 as the table primary key. | No | service | [vp-external-id](../spec/vp-external-id.skill/vp-external-id.skill.md) | spec only | [source](../spec/vp-external-id.skill/vp-external-id.skill.md#goal) |
| `http-proto` — HTTP form of proto | Serve HTTP routes from the shared proto in the currently co-hosted HTTP/gRPC mode. | No | service | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | implemented | [source](../spec/vp-http-api.skill/vp-http-api.skill.md#scope) |
| `edit-timestamps` — Edit timestamps | Record edit metadata for selected tables. | No | service, cli | `vp-edit-timestamp` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `request-idempotency` — Stored-answer idempotency | Recognize a request key and return the first stored answer. | No | service | `vp-idempotency` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `deferred-work` — TaskBox | Persist and claim deferred work. | No | service | `planned-taskbox` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#library-candidates) |
| `inbox` — Inbox | Track incoming work for reliable processing. | No | service | `planned-inbox` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `outbox` — Outbox | Persist outgoing work with application changes. | No | service | `planned-outbox` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `sqlite` — SQLite persistence | Alternative own-store infrastructure for one SQLite file. | No | service, cli | `vp-sqlite` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `data-cache` — External data cache | Cache selected external reads with a DB and client capability. | No | service, cli | `vp-cache-data` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `kafka-inbound` — Kafka listener | Receive Kafka messages through an entry/listener. | No | service, cli | `planned-kafka-listener` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `rabbitmq-inbound` — RabbitMQ listener | Receive RabbitMQ messages through an entry/listener. | No | service, cli | `planned-rabbitmq-listener` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `kafka-outbound` — Kafka producer | Publish external messages through broker integration. | No | service, cli | `planned-kafka-producer` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `rabbitmq-outbound` — RabbitMQ producer | Publish external messages through broker integration. | No | service, cli | `planned-rabbitmq-producer` (planned) | planned | [source](../agent/design-rethink/wave-3/roadmap-source.md#variation-points-by-application-type) |
| `metrics` — Management metrics | Expose metrics on the management port when its VP is designed. | No | service | `planned-metrics` (planned) | planned | [source](../spec/vp-health.skill/vp-health.skill.md#scope) |

Structural client/service foundations are documented in [base capabilities](base-capabilities.md); they are not extra selectable VPs. Gherkin files, sample access middleware and library candidates are not independent catalog features. The [dependency graph](dependencies.md) supplies cross-tree constraints; [roadmap](roadmap.md) is the single status/next-work view.
