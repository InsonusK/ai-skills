# Dependencies and example lineage

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](catalog.md#maintenance).

Arrows point from the dependent capability to its prerequisite/contract. This is
a graph, not a tree: a node can have several parents. `requires-any` is one grouped
OR requirement. Conditional requirements apply only to the stated mode/table;
they are not universal build-order edges. Requiring PostgreSQL for row-version
and requiring row-version for mutable PostgreSQL tables are contextual selection
rules, not a circular implementation order.

| Relation | Meaning |
|---|---|
| requires | prerequisite when the stated condition applies |
| requires-any | at least one target from the same listed group |
| shares-contract | independent capabilities meet through a common interface/schema |
| unresolved | a relation or its composition is not approved yet |
| example-built-on | source lineage of one executable example; never a product prerequisite |

## Current contract graph

@import "./diagrams/dependencies-current.mmd" {as="mermaid"}

## Planned and unresolved graph

Isolated planned nodes have no confirmed prerequisite beyond the family model;
no dependencies are invented to make the drawing connected.

@import "./diagrams/dependencies-planned.mmd" {as="mermaid"}

## Typed relations

| From | Relation | To / any-of group | Condition | State | Meaning / evidence |
|---|---|---|---|---|---|
| [base-plateau-extension](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-health](../spec/vp-health.skill/vp-health.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-logging](../spec/vp-logging.skill/vp-logging.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-external-id](../spec/vp-external-id.skill/vp-external-id.skill.md) | requires | [base-plateau](../spec/base-plateau.skill/base-plateau.skill.md) | Always for this contract | current | All current capabilities attach to the startup-only base. [source](../spec/base-plateau.skill/base-plateau.skill.md#goal) |
| [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md) | requires-any | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md), [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | Always for this contract | current | At least one client transport; this is one OR requirement, not two mandatory clients. [source](../spec/vp-client-retry.skill/vp-client-retry.skill.md#goal) |
| [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | requires | Own-store DB capability | Always for this contract | current | DB semantics are generic; current stack examples realize them over PostgreSQL. [source](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md#goal) |
| [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | requires | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | Always for this contract | current | Current shared scope attaches this capability table by table to PostgreSQL. [source](../spec/vp-row-version.skill/vp-row-version.skill.md#scope) |
| [vp-external-id](../spec/vp-external-id.skill/vp-external-id.skill.md) | requires | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | Always for this contract | current | Current shared scope attaches this capability table by table to PostgreSQL. [source](../spec/vp-external-id.skill/vp-external-id.skill.md#scope) |
| [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | requires | [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | table rows change after creation | current | Mutable tables take version protection; this is contextual table policy, not a build-order edge. [source](../spec/vp-postgres.skill/vp-postgres.skill.md#classify-every-table) |
| [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | requires | [vp-external-id](../spec/vp-external-id.skill/vp-external-id.skill.md) | row identity assigned by an external caller | current | Caller-created rows take external identity independently of mutable/immutable classification. [source](../spec/vp-postgres.skill/vp-postgres.skill.md#classify-every-table) |
| [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | requires | [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | HTTP contract mode is proto | current | The current proto mode explicitly co-hosts gRPC; OpenAPI-only HTTP has no such prerequisite. [source](../spec/vp-http-api.skill/vp-http-api.skill.md#scope) |
| [vp-health](../spec/vp-health.skill/vp-health.skill.md) | shares-contract | Readiness check contract | Always for this contract | current | Independent optional capabilities meet through a readiness-check interface. [source](../spec/vp-health.skill/vp-health.skill.md#take-the-readiness-checks-through-a-contract-no-variation-point-owns) |
| [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | shares-contract | Readiness check contract | Always for this contract | current | Independent optional capabilities meet through a readiness-check interface. [source](../spec/vp-postgres.skill/vp-postgres.skill.md#bring-the-readiness-check) |
| [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | shares-contract | Served proto contract | HTTP contract mode is proto | current | Shared schema/serialization is distinct from the explicit proto-mode co-hosting condition. [source](../spec/vp-http-api.skill/vp-http-api.skill.md#serve-the-http-form-of-a-proto-contract-from-the-proto-file) |
| [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | shares-contract | Served proto contract | Always for this contract | current | Shared schema/serialization is distinct from the explicit proto-mode co-hosting condition. [source](../spec/vp-http-api.skill/vp-http-api.skill.md#serve-the-http-form-of-a-proto-contract-from-the-proto-file) |
| `vp-cache-data` (planned) | requires | Own-store DB capability | Always for this contract | planned | The accepted cache proposal needs storage and external API access; exact variants are not selected. [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `vp-cache-data` (planned) | requires | External API client capability | Always for this contract | planned | The accepted cache proposal needs storage and external API access; exact variants are not selected. [source](../agent/design-rethink/wave-3/roadmap-source.md#status) |
| `vp-cache-data` (planned) | unresolved | Layer call directions | Always for this contract | unresolved | The earlier service wrapper would call another service; no compliant replacement composition is approved. [source](../agent/design-rethink/wave-3/roadmap-source.md#decisions-and-open-questions-of-the-queued-vps) |
| `planned-taskbox` (planned) | unresolved | Transactional claim/publication contract | Always for this contract | unresolved | Claims must own a transaction; how worker claims/publication compose with command UoW remains undecided. [source](../agent/design-rethink/wave-3/roadmap-source.md#decisions-and-open-questions-of-the-queued-vps) |
| `planned-inbox` (planned) | unresolved | Transactional claim/publication contract | Always for this contract | unresolved | Claims must own a transaction; how worker claims/publication compose with command UoW remains undecided. [source](../agent/design-rethink/wave-3/roadmap-source.md#decisions-and-open-questions-of-the-queued-vps) |
| `planned-outbox` (planned) | unresolved | Transactional claim/publication contract | Always for this contract | unresolved | Claims must own a transaction; how worker claims/publication compose with command UoW remains undecided. [source](../agent/design-rethink/wave-3/roadmap-source.md#decisions-and-open-questions-of-the-queued-vps) |
| `planned-metrics` (planned) | unresolved | [vp-health](../spec/vp-health.skill/vp-health.skill.md) | Always for this contract | unresolved | A shared management port is planned; requiring health itself versus shared hosting is not decided. [source](../spec/vp-health.skill/vp-health.skill.md#scope) |
| `planned-taskbox` (planned) | requires | Storage: persistent and/or cache | Always for this contract | planned | Reference-level prerequisite; does not force all tasks into a persistent DB. [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#feature-diagram) |
| `planned-inbox` (planned) | requires | `planned-taskbox` (planned) | Always for this contract | planned | The approved feature reference places Inbox over TaskBox. [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#feature-diagram) |
| `planned-outbox` (planned) | requires | `planned-taskbox` (planned) | Always for this contract | planned | Outbox buffers outbound calls as TaskBox work. [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#feature-diagram) |
| `planned-outbox` (planned) | requires-any | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md), [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md), `planned-kafka-producer` (planned), `planned-rabbitmq-producer` (planned) | Always for this contract | planned | One outbound protocol adapter is needed for eventual dispatch; this is one any-of group. [source](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#feature-diagram) |

## Example-built-on evidence

These rows are derived from every `attach*.allow` base declaration, including proto-mode examples. They do not add dependencies to the contract graph.

| Stack | Example owner | Relation | Base example | Evidence |
|---|---|---|---|---|
| go | [base-plateau-extension](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | example-built-on | [vp-http-api/examples](../go/vp-http-api-in-go.skill/examples) | [attach.allow](../go/base-plateau-extension-in-go.skill/attach.allow) |
| go | [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md) | example-built-on | [base-plateau/examples](../go/base-plateau-in-go.skill/examples) | [attach.allow](../go/vp-cli-api-in-go.skill/attach.allow) |
| go | [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md) | example-built-on | [vp-http-client/examples](../go/vp-http-client-in-go.skill/examples) | [attach.allow](../go/vp-client-retry-in-go.skill/attach.allow) |
| go | [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | example-built-on | [base-plateau/examples](../go/base-plateau-in-go.skill/examples) | [attach.allow](../go/vp-grpc-api-in-go.skill/attach.allow) |
| go | [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | example-built-on | [base-plateau/examples](../go/base-plateau-in-go.skill/examples) | [attach.allow](../go/vp-grpc-client-in-go.skill/attach.allow) |
| go | [vp-health](../spec/vp-health.skill/vp-health.skill.md) | example-built-on | [base-plateau/examples](../go/base-plateau-in-go.skill/examples) | [attach.allow](../go/vp-health-in-go.skill/attach.allow) |
| go | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | example-built-on | [vp-grpc-api/examples](../go/vp-grpc-api-in-go.skill/examples) | [attach-proto.allow](../go/vp-http-api-in-go.skill/attach-proto.allow) |
| go | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | example-built-on | [base-plateau/examples](../go/base-plateau-in-go.skill/examples) | [attach.allow](../go/vp-http-api-in-go.skill/attach.allow) |
| go | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md) | example-built-on | [base-plateau/examples](../go/base-plateau-in-go.skill/examples) | [attach.allow](../go/vp-http-client-in-go.skill/attach.allow) |
| go | [vp-logging](../spec/vp-logging.skill/vp-logging.skill.md) | example-built-on | [base-plateau/examples](../go/base-plateau-in-go.skill/examples) | [attach.allow](../go/vp-logging-in-go.skill/attach.allow) |
| go | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | example-built-on | [vp-http-api/examples-proto](../go/vp-http-api-in-go.skill/examples-proto) | [attach.allow](../go/vp-postgres-in-go.skill/attach.allow) |
| go | [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | example-built-on | [vp-postgres/examples](../go/vp-postgres-in-go.skill/examples) | [attach.allow](../go/vp-row-version-in-go.skill/attach.allow) |
| go | [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | example-built-on | [vp-postgres/examples](../go/vp-postgres-in-go.skill/examples) | [attach.allow](../go/vp-unit-of-work-in-go.skill/attach.allow) |
| dotnet | [base-plateau-extension](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | example-built-on | [vp-http-api/examples](../dotnet/vp-http-api-in-dotnet.skill/examples) | [attach.allow](../dotnet/base-plateau-extension-in-dotnet.skill/attach.allow) |
| dotnet | [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md) | example-built-on | [base-plateau/examples](../dotnet/base-plateau-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-cli-api-in-dotnet.skill/attach.allow) |
| dotnet | [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md) | example-built-on | [vp-http-client/examples](../dotnet/vp-http-client-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-client-retry-in-dotnet.skill/attach.allow) |
| dotnet | [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | example-built-on | [base-plateau/examples](../dotnet/base-plateau-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-grpc-api-in-dotnet.skill/attach.allow) |
| dotnet | [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | example-built-on | [base-plateau/examples](../dotnet/base-plateau-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-grpc-client-in-dotnet.skill/attach.allow) |
| dotnet | [vp-health](../spec/vp-health.skill/vp-health.skill.md) | example-built-on | [base-plateau/examples](../dotnet/base-plateau-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-health-in-dotnet.skill/attach.allow) |
| dotnet | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | example-built-on | [vp-grpc-api/examples](../dotnet/vp-grpc-api-in-dotnet.skill/examples) | [attach-proto.allow](../dotnet/vp-http-api-in-dotnet.skill/attach-proto.allow) |
| dotnet | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | example-built-on | [base-plateau/examples](../dotnet/base-plateau-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-http-api-in-dotnet.skill/attach.allow) |
| dotnet | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md) | example-built-on | [base-plateau/examples](../dotnet/base-plateau-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-http-client-in-dotnet.skill/attach.allow) |
| dotnet | [vp-logging](../spec/vp-logging.skill/vp-logging.skill.md) | example-built-on | [base-plateau/examples](../dotnet/base-plateau-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-logging-in-dotnet.skill/attach.allow) |
| dotnet | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | example-built-on | [vp-cli-api/examples](../dotnet/vp-cli-api-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-postgres-in-dotnet.skill/attach.allow) |
| dotnet | [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | example-built-on | [vp-postgres/examples](../dotnet/vp-postgres-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-row-version-in-dotnet.skill/attach.allow) |
| dotnet | [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | example-built-on | [vp-postgres/examples](../dotnet/vp-postgres-in-dotnet.skill/examples) | [attach.allow](../dotnet/vp-unit-of-work-in-dotnet.skill/attach.allow) |
| python | [base-plateau-extension](../spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | example-built-on | [vp-http-api/examples](../python/vp-http-api-in-python.skill/examples) | [attach.allow](../python/base-plateau-extension-in-python.skill/attach.allow) |
| python | [vp-cli-api](../spec/vp-cli-api.skill/vp-cli-api.skill.md) | example-built-on | [base-plateau/examples](../python/base-plateau-in-python.skill/examples) | [attach.allow](../python/vp-cli-api-in-python.skill/attach.allow) |
| python | [vp-client-retry](../spec/vp-client-retry.skill/vp-client-retry.skill.md) | example-built-on | [vp-http-client/examples](../python/vp-http-client-in-python.skill/examples) | [attach.allow](../python/vp-client-retry-in-python.skill/attach.allow) |
| python | [vp-grpc-api](../spec/vp-grpc-api.skill/vp-grpc-api.skill.md) | example-built-on | [base-plateau/examples](../python/base-plateau-in-python.skill/examples) | [attach.allow](../python/vp-grpc-api-in-python.skill/attach.allow) |
| python | [vp-grpc-client](../spec/vp-grpc-client.skill/vp-grpc-client.skill.md) | example-built-on | [base-plateau/examples](../python/base-plateau-in-python.skill/examples) | [attach.allow](../python/vp-grpc-client-in-python.skill/attach.allow) |
| python | [vp-health](../spec/vp-health.skill/vp-health.skill.md) | example-built-on | [base-plateau/examples](../python/base-plateau-in-python.skill/examples) | [attach.allow](../python/vp-health-in-python.skill/attach.allow) |
| python | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | example-built-on | [vp-grpc-api/examples](../python/vp-grpc-api-in-python.skill/examples) | [attach-proto.allow](../python/vp-http-api-in-python.skill/attach-proto.allow) |
| python | [vp-http-api](../spec/vp-http-api.skill/vp-http-api.skill.md) | example-built-on | [base-plateau/examples](../python/base-plateau-in-python.skill/examples) | [attach.allow](../python/vp-http-api-in-python.skill/attach.allow) |
| python | [vp-http-client](../spec/vp-http-client.skill/vp-http-client.skill.md) | example-built-on | [base-plateau/examples](../python/base-plateau-in-python.skill/examples) | [attach.allow](../python/vp-http-client-in-python.skill/attach.allow) |
| python | [vp-logging](../spec/vp-logging.skill/vp-logging.skill.md) | example-built-on | [base-plateau/examples](../python/base-plateau-in-python.skill/examples) | [attach.allow](../python/vp-logging-in-python.skill/attach.allow) |
| python | [vp-postgres](../spec/vp-postgres.skill/vp-postgres.skill.md) | example-built-on | [vp-http-api/examples-proto](../python/vp-http-api-in-python.skill/examples-proto) | [attach.allow](../python/vp-postgres-in-python.skill/attach.allow) |
| python | [vp-row-version](../spec/vp-row-version.skill/vp-row-version.skill.md) | example-built-on | [vp-postgres/examples](../python/vp-postgres-in-python.skill/examples) | [attach.allow](../python/vp-row-version-in-python.skill/attach.allow) |
| python | [vp-unit-of-work](../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md) | example-built-on | [vp-postgres/examples](../python/vp-postgres-in-python.skill/examples) | [attach.allow](../python/vp-unit-of-work-in-python.skill/attach.allow) |

In particular, PostgreSQL examples use HTTP proto mode in Go/Python and CLI in .NET. Retry examples use an HTTP client although the contract also allows gRPC. Shared readiness does not require both DB and health to be selected. HTTP proto mode is explicitly co-hosted with gRPC by its current Scope; shared schema alone does not create that requirement for other HTTP modes.
