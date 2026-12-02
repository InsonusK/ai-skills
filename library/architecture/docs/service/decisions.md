# Architecture decision index

> Generated view of [catalog.json](catalog.json) and current catalog assets; edit the source model, then regenerate as described in [Catalog maintenance](README.md#maintenance).

This index discovers every active ADR in current spec/stack skill owners, plus the shared layer/client contracts, .NET layer contract and feature-reference owner. Decisions stay owned by their skills. Stack-specific choices remain stack-specific. An index entry means a recorded decision exists, not that an implementation was rerun.

Declared status is shown literally. `not declared` preserves older metadata; it is not a newly assigned accepted/rejected status. Superseded records are not active recommendations: reach their history through the replacing ADR.

## Shared specifications

| Record | Owner | Declared status |
|---|---|---|
| [command registry and middleware lists](../../implementation/service/spec/base-plateau-extension.skill/adr/command-registry-and-middleware-lists.md) | [base-plateau-extension](../../implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | not declared |
| [fixed middleware inside the entry](../../implementation/service/spec/base-plateau-extension.skill/adr/fixed-middleware-inside-the-entry.md) | [base-plateau-extension](../../implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md) | not declared |
| [one startup command](../../implementation/service/spec/base-plateau.skill/adr/one-startup-command.md) | [base-plateau](../../implementation/service/spec/base-plateau.skill/base-plateau.skill.md) | not declared |
| [a taken id is a conflict](../../implementation/service/spec/vp-external-id.skill/adr/a-taken-id-is-a-conflict.md) | [vp-external-id](../../implementation/service/spec/vp-external-id.skill/vp-external-id.skill.md) | not declared |
| [uuid v7 as the primary key](../../implementation/service/spec/vp-external-id.skill/adr/uuid-v7-as-the-primary-key.md) | [vp-external-id](../../implementation/service/spec/vp-external-id.skill/vp-external-id.skill.md) | not declared |
| [health on the management port](../../implementation/service/spec/vp-health.skill/adr/health-on-the-management-port.md) | [vp-health](../../implementation/service/spec/vp-health.skill/vp-health.skill.md) | not declared |
| [shared contract and example operations](../../implementation/service/spec/vp-http-api.skill/adr/shared-contract-and-example-operations.md) | [vp-http-api](../../implementation/service/spec/vp-http-api.skill/vp-http-api.skill.md) | not declared |
| [conformance scenarios copied into each stack](../../implementation/service/spec/vp-logging.skill/adr/conformance-scenarios-copied-into-each-stack.md) | [vp-logging](../../implementation/service/spec/vp-logging.skill/vp-logging.skill.md) | not declared |
| [unparsed body fails closed](../../implementation/service/spec/vp-logging.skill/adr/unparsed-body-fails-closed.md) | [vp-logging](../../implementation/service/spec/vp-logging.skill/vp-logging.skill.md) | not declared |
| [a selector is no snapshot](../../implementation/service/spec/vp-postgres.skill/adr/a-selector-is-no-snapshot.md) | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md) | not declared |
| [order and page on the selector](../../implementation/service/spec/vp-postgres.skill/adr/order-and-page-on-the-selector.md) | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md) | not declared |
| [rejected loaded data is service failure](../../implementation/service/spec/vp-postgres.skill/adr/rejected-loaded-data-is-service-failure.md) | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md) | accepted |
| [repository selector and specification](../../implementation/service/spec/vp-postgres.skill/adr/repository-selector-and-specification.md) | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md) | not declared |
| [test database from the project](../../implementation/service/spec/vp-postgres.skill/adr/test-database-from-the-project.md) | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md) | not declared |
| [two forms rows and entities](../../implementation/service/spec/vp-postgres.skill/adr/two-forms-rows-and-entities.md) | [vp-postgres](../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md) | not declared |
| [one check in the write](../../implementation/service/spec/vp-row-version.skill/adr/one-check-in-the-write.md) | [vp-row-version](../../implementation/service/spec/vp-row-version.skill/vp-row-version.skill.md) | not declared |
| [version compared by the base repository](../../implementation/service/spec/vp-row-version.skill/adr/version-compared-by-the-base-repository.md) | [vp-row-version](../../implementation/service/spec/vp-row-version.skill/vp-row-version.skill.md) | not declared |
| [version kept by the engine](../../implementation/service/spec/vp-row-version.skill/adr/version-kept-by-the-engine.md) | [vp-row-version](../../implementation/service/spec/vp-row-version.skill/vp-row-version.skill.md) | not declared |

## go realizations

| Record | Owner | Declared status |
|---|---|---|
| [untyped middleware with typed adapter](../../implementation/service/go/base-plateau-extension-in-go.skill/adr/untyped-middleware-with-typed-adapter.md) | [base-plateau-extension-in-go](../../implementation/service/go/base-plateau-extension-in-go.skill/base-plateau-extension-in-go.skill.md) | not declared |
| [goose migrations checked against the rows](../../implementation/service/go/vp-postgres-in-go.skill/adr/goose-migrations-checked-against-the-rows.md) | [vp-postgres-in-go](../../implementation/service/go/vp-postgres-in-go.skill/vp-postgres-in-go.skill.md) | not declared |
| [repository over gorm](../../implementation/service/go/vp-postgres-in-go.skill/adr/repository-over-gorm.md) | [vp-postgres-in-go](../../implementation/service/go/vp-postgres-in-go.skill/vp-postgres-in-go.skill.md) | not declared |
| [service scenarios on the real engine](../../implementation/service/go/vp-postgres-in-go.skill/adr/service-scenarios-on-the-real-engine.md) | [vp-postgres-in-go](../../implementation/service/go/vp-postgres-in-go.skill/vp-postgres-in-go.skill.md) | not declared |
| [statements routed by a gorm plugin](../../implementation/service/go/vp-unit-of-work-in-go.skill/adr/statements-routed-by-a-gorm-plugin.md) | [vp-unit-of-work-in-go](../../implementation/service/go/vp-unit-of-work-in-go.skill/vp-unit-of-work-in-go.skill.md) | not declared |

## dotnet realizations

| Record | Owner | Declared status |
|---|---|---|
| [registration methods in program](../../implementation/service/dotnet/base-plateau-extension-in-dotnet.skill/adr/registration-methods-in-program.md) | [base-plateau-extension-in-dotnet](../../implementation/service/dotnet/base-plateau-extension-in-dotnet.skill/base-plateau-extension-in-dotnet.skill.md) | not declared |
| [mediatr 12 as the handler contract](../../implementation/service/dotnet/base-plateau-in-dotnet.skill/adr/mediatr-12-as-the-handler-contract.md) | [base-plateau-in-dotnet](../../implementation/service/dotnet/base-plateau-in-dotnet.skill/base-plateau-in-dotnet.skill.md) | not declared |
| [own json log provider](../../implementation/service/dotnet/base-plateau-in-dotnet.skill/adr/own-json-log-provider.md) | [base-plateau-in-dotnet](../../implementation/service/dotnet/base-plateau-in-dotnet.skill/base-plateau-in-dotnet.skill.md) | not declared |
| [service collection without generic host](../../implementation/service/dotnet/base-plateau-in-dotnet.skill/adr/service-collection-without-generic-host.md) | [base-plateau-in-dotnet](../../implementation/service/dotnet/base-plateau-in-dotnet.skill/base-plateau-in-dotnet.skill.md) | not declared |
| [system commandline for parsing](../../implementation/service/dotnet/vp-cli-api-in-dotnet.skill/adr/system-commandline-for-parsing.md) | [vp-cli-api-in-dotnet](../../implementation/service/dotnet/vp-cli-api-in-dotnet.skill/vp-cli-api-in-dotnet.skill.md) | not declared |
| [grpc tools at build time](../../implementation/service/dotnet/vp-grpc-api-in-dotnet.skill/adr/grpc-tools-at-build-time.md) | [vp-grpc-api-in-dotnet](../../implementation/service/dotnet/vp-grpc-api-in-dotnet.skill/vp-grpc-api-in-dotnet.skill.md) | not declared |
| [ihealthcheck as the readiness check](../../implementation/service/dotnet/vp-health-in-dotnet.skill/adr/ihealthcheck-as-the-readiness-check.md) | [vp-health-in-dotnet](../../implementation/service/dotnet/vp-health-in-dotnet.skill/vp-health-in-dotnet.skill.md) | not declared |
| [http form by routes over generated messages](../../implementation/service/dotnet/vp-http-api-in-dotnet.skill/adr/http-form-by-routes-over-generated-messages.md) | [vp-http-api-in-dotnet](../../implementation/service/dotnet/vp-http-api-in-dotnet.skill/vp-http-api-in-dotnet.skill.md) | not declared |
| [minimal api with binding and one error middleware](../../implementation/service/dotnet/vp-http-api-in-dotnet.skill/adr/minimal-api-with-binding-and-one-error-middleware.md) | [vp-http-api-in-dotnet](../../implementation/service/dotnet/vp-http-api-in-dotnet.skill/vp-http-api-in-dotnet.skill.md) | not declared |
| [one outcome project for every client](../../implementation/service/dotnet/vp-http-client-in-dotnet.skill/adr/one-outcome-project-for-every-client.md) | [vp-http-client-in-dotnet](../../implementation/service/dotnet/vp-http-client-in-dotnet.skill/vp-http-client-in-dotnet.skill.md) | not declared |
| [own masking not serilog](../../implementation/service/dotnet/vp-logging-in-dotnet.skill/adr/own-masking-not-serilog.md) | [vp-logging-in-dotnet](../../implementation/service/dotnet/vp-logging-in-dotnet.skill/vp-logging-in-dotnet.skill.md) | not declared |
| [a store saves at once](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/a-store-saves-at-once.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [cli for the database examples](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/cli-for-the-database-examples.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [entities mapped by ef core](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/entities-mapped-by-ef-core.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [failures told by a command middleware](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/failures-told-by-a-command-middleware.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [migration job as a project](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/migration-job-as-a-project.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [one scope per command](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/one-scope-per-command.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [repository over ardalis specifications](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/repository-over-ardalis-specifications.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [the context tracks one command](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/adr/the-context-tracks-one-command.md) | [vp-postgres-in-dotnet](../../implementation/service/dotnet/vp-postgres-in-dotnet.skill/vp-postgres-in-dotnet.skill.md) | not declared |
| [saves watched by an interceptor](../../implementation/service/dotnet/vp-unit-of-work-in-dotnet.skill/adr/saves-watched-by-an-interceptor.md) | [vp-unit-of-work-in-dotnet](../../implementation/service/dotnet/vp-unit-of-work-in-dotnet.skill/vp-unit-of-work-in-dotnet.skill.md) | not declared |

## python realizations

| Record | Owner | Declared status |
|---|---|---|
| [async handlers](../../implementation/service/python/base-plateau-in-python.skill/adr/async-handlers.md) | [base-plateau-in-python](../../implementation/service/python/base-plateau-in-python.skill/base-plateau-in-python.skill.md) | not declared |
| [stdlib logging](../../implementation/service/python/base-plateau-in-python.skill/adr/stdlib-logging.md) | [base-plateau-in-python](../../implementation/service/python/base-plateau-in-python.skill/base-plateau-in-python.skill.md) | not declared |
| [click with coroutine actions](../../implementation/service/python/vp-cli-api-in-python.skill/adr/click-with-coroutine-actions.md) | [vp-cli-api-in-python](../../implementation/service/python/vp-cli-api-in-python.skill/vp-cli-api-in-python.skill.md) | not declared |
| [generated code inside the package](../../implementation/service/python/vp-grpc-api-in-python.skill/adr/generated-code-inside-the-package.md) | [vp-grpc-api-in-python](../../implementation/service/python/vp-grpc-api-in-python.skill/vp-grpc-api-in-python.skill.md) | not declared |
| [grpcio aio with a chain of middleware](../../implementation/service/python/vp-grpc-api-in-python.skill/adr/grpcio-aio-with-a-chain-of-middleware.md) | [vp-grpc-api-in-python](../../implementation/service/python/vp-grpc-api-in-python.skill/vp-grpc-api-in-python.skill.md) | not declared |
| [asyncio server without a framework](../../implementation/service/python/vp-health-in-python.skill/adr/asyncio-server-without-a-framework.md) | [vp-health-in-python](../../implementation/service/python/vp-health-in-python.skill/vp-health-in-python.skill.md) | not declared |
| [annotations imported at run time](../../implementation/service/python/vp-http-api-in-python.skill/adr/annotations-imported-at-run-time.md) | [vp-http-api-in-python](../../implementation/service/python/vp-http-api-in-python.skill/vp-http-api-in-python.skill.md) | not declared |
| [contract read from the project tree](../../implementation/service/python/vp-http-api-in-python.skill/adr/contract-read-from-the-project-tree.md) | [vp-http-api-in-python](../../implementation/service/python/vp-http-api-in-python.skill/vp-http-api-in-python.skill.md) | not declared |
| [fastapi with binding and error handlers](../../implementation/service/python/vp-http-api-in-python.skill/adr/fastapi-with-binding-and-error-handlers.md) | [vp-http-api-in-python](../../implementation/service/python/vp-http-api-in-python.skill/vp-http-api-in-python.skill.md) | not declared |
| [http form by routes over generated messages](../../implementation/service/python/vp-http-api-in-python.skill/adr/http-form-by-routes-over-generated-messages.md) | [vp-http-api-in-python](../../implementation/service/python/vp-http-api-in-python.skill/vp-http-api-in-python.skill.md) | not declared |
| [middlewares by route match](../../implementation/service/python/vp-http-api-in-python.skill/adr/middlewares-by-route-match.md) | [vp-http-api-in-python](../../implementation/service/python/vp-http-api-in-python.skill/vp-http-api-in-python.skill.md) | not declared |
| [httpx2 and one outcome module](../../implementation/service/python/vp-http-client-in-python.skill/adr/httpx2-and-one-outcome-module.md) | [vp-http-client-in-python](../../implementation/service/python/vp-http-client-in-python.skill/vp-http-client-in-python.skill.md) | not declared |
| [alembic migrations checked against the rows](../../implementation/service/python/vp-postgres-in-python.skill/adr/alembic-migrations-checked-against-the-rows.md) | [vp-postgres-in-python](../../implementation/service/python/vp-postgres-in-python.skill/vp-postgres-in-python.skill.md) | not declared |
| [repository over sqlalchemy](../../implementation/service/python/vp-postgres-in-python.skill/adr/repository-over-sqlalchemy.md) | [vp-postgres-in-python](../../implementation/service/python/vp-postgres-in-python.skill/vp-postgres-in-python.skill.md) | not declared |
| [calls routed by a context variable](../../implementation/service/python/vp-unit-of-work-in-python.skill/adr/calls-routed-by-a-context-variable.md) | [vp-unit-of-work-in-python](../../implementation/service/python/vp-unit-of-work-in-python.skill/vp-unit-of-work-in-python.skill.md) | not declared |

## Shared layer/client contracts

| Record | Owner | Declared status |
|---|---|---|
| [api dtos returned to service](../../../develop/core/api-client.skill/adr/api-dtos-returned-to-service.md) | [api-client](../../../develop/core/api-client.skill/api-client.skill.md) | accepted |
| [client not adapter](../../../develop/core/api-client.skill/adr/client-not-adapter.md) | [api-client](../../../develop/core/api-client.skill/api-client.skill.md) | not declared |
| [entity clients and system services](../../../develop/core/api-client.skill/adr/entity-clients-and-system-services.md) | [api-client](../../../develop/core/api-client.skill/api-client.skill.md) | not declared |
| [protocol neutral client contract](../../../develop/core/api-client.skill/adr/protocol-neutral-client-contract.md) | [api-client](../../../develop/core/api-client.skill/api-client.skill.md) | not declared |
| [layer contract links](../../../develop/core/app-layers.skill/adr/layer-contract-links.md) | [app-layers](../../../develop/core/app-layers.skill/app-layers.skill.md) | not declared |
| [layer map and owned rules](../../../develop/core/app-layers.skill/adr/layer-map-and-owned-rules.md) | [app-layers](../../../develop/core/app-layers.skill/app-layers.skill.md) | not declared |
| [service wraps one infrastructure](../../../develop/core/app-layers.skill/adr/service-wraps-one-infrastructure.md) | [app-layers](../../../develop/core/app-layers.skill/app-layers.skill.md) | not declared |
| [sibling client and system service boundaries](../../../develop/core/app-layers.skill/adr/sibling-client-and-system-service-boundaries.md) | [app-layers](../../../develop/core/app-layers.skill/app-layers.skill.md) | not declared |
| [api runs independent commands](../../../develop/core/app-api-layer.skill/adr/api-runs-independent-commands.md) | [app-api-layer](../../../develop/core/app-api-layer.skill/app-api-layer.skill.md) | not declared |
| [commands named command](../../../develop/core/app-command-layer.skill/adr/commands-named-command.md) | [app-command-layer](../../../develop/core/app-command-layer.skill/app-command-layer.skill.md) | not declared |
| [nested command through pipeline](../../../develop/core/app-command-layer.skill/adr/nested-command-through-pipeline.md) | [app-command-layer](../../../develop/core/app-command-layer.skill/app-command-layer.skill.md) | not declared |

## .NET layer contract

| Record | Owner | Declared status |
|---|---|---|
| [client and service sibling projects](../../../develop/dotnet/app-layers-in-dotnet.skill/adr/client-and-service-sibling-projects.md) | [app-layers-in-dotnet](../../../develop/dotnet/app-layers-in-dotnet.skill/app-layers-in-dotnet.skill.md) | accepted |
| [commands project and service interfaces](../../../develop/dotnet/app-layers-in-dotnet.skill/adr/commands-project-and-service-interfaces.md) | [app-layers-in-dotnet](../../../develop/dotnet/app-layers-in-dotnet.skill/app-layers-in-dotnet.skill.md) | not declared |
| [external system service and api client names](../../../develop/dotnet/app-layers-in-dotnet.skill/adr/external-system-service-and-api-client-names.md) | [app-layers-in-dotnet](../../../develop/dotnet/app-layers-in-dotnet.skill/app-layers-in-dotnet.skill.md) | accepted |
| [service qualified namespaces](../../../develop/dotnet/app-layers-in-dotnet.skill/adr/service-qualified-namespaces.md) | [app-layers-in-dotnet](../../../develop/dotnet/app-layers-in-dotnet.skill/app-layers-in-dotnet.skill.md) | not declared |

## Feature-model authoring

| Record | Owner | Declared status |
|---|---|---|
| [service reference with cli](../../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/adr/service-reference-with-cli.md) | [feature-map-create](../../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/feature-map-create.skill.md) | accepted |

## Architecture authoring contracts

| Record | Owner | Declared status |
|---|---|---|
| [shared documentation contract](../../authoring/architecture-documentation.skill/adr/shared-documentation-contract.md) | [architecture-documentation](../../authoring/architecture-documentation.skill/architecture-documentation.skill.md) | accepted |
| [capability model before coverage](../../authoring/architecture-feature-map-create.skill/adr/capability-model-before-coverage.md) | [architecture-feature-map-create](../../authoring/architecture-feature-map-create.skill/architecture-feature-map-create.skill.md) | accepted |
| [kind admission and layout](../../authoring/architecture-kind-create.skill/adr/kind-admission-and-layout.md) | [architecture-kind-create](../../authoring/architecture-kind-create.skill/architecture-kind-create.skill.md) | accepted |
| [scoped verifiable delivery](../../authoring/architecture-vp-create.skill/adr/scoped-verifiable-delivery.md) | [architecture-vp-create](../../authoring/architecture-vp-create.skill/architecture-vp-create.skill.md) | accepted |
| [choice and delivery state](../../authoring/architecture-vp-map-create.skill/adr/choice-and-delivery-state.md) | [architecture-vp-map-create](../../authoring/architecture-vp-map-create.skill/architecture-vp-map-create.skill.md) | accepted |

The Client/Service boundary is owned by the API DTO, protocol-neutral contract, entity-client/system-service and sibling-boundary ADRs above. API, command and domain implementation rules belong to their layer contracts; no app-service-layer is introduced. .NET external-system service/client project names are local realizations of those boundaries.

Open queue/cache choices are not accepted ADRs; see [roadmap](vp-map.md#planned-work) and [backlog](backlog/README.md#queue).
