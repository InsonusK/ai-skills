# Architecture catalog (in progress)

A new way to describe applications: **one base plateau + variation points that attach to it**,
instead of one plateau per combination of features. It is built here, beside the old catalogs
(`library/{stack}/architecture/`, `library/common-workflow/architecture/design/plateau-map/`),
which stay untouched until this one replaces them.

Start with the [catalog guide](docs/catalog.md):
[features](docs/feature-map.md), [feature-to-VP coverage](docs/feature-vp-coverage.md), [VP choices](docs/vp-map.md),
[typed dependencies](docs/dependencies.md), [roadmap and stack status](docs/roadmap.md)
and [architecture decisions](docs/decisions.md).

## Model

The layers and who may call whom are defined once in `library/develop/core/app-layers`
(Go: `library/develop/go/app-layers-in-go`, dotnet: `library/develop/dotnet/app-layers-in-dotnet`, Python: `library/develop/python/app-layers-in-python`). The base plateau fills api, command and domain;
variation points add entries above and services below.

@import "./diagrams/model.mmd" {as="mermaid"}

\* Startup is part of the base plateau only: an API variation point replaces it.

Every entry point is one `Entry` in the `[entries]` list of the composition root, run together
by the base plateau's runner (Go: `entry.RunAll`, dotnet: `EntryRunner.RunAllAsync`, Python: `run_all`): an API variation point replaces the startup
entry with its own, the health variation point adds one, so variation points combine by
listing, with no code written for a combination. Two optional variation points that work
together meet the same way: through a contract neither owns (a database and health, through
the readiness check), each proving its half against it, with no example for the pair.

How a variation point attaches — the extension points, the command registry, and the two
ordered lists of middleware (around commands, around an API's requests), every middleware
in a directory of its own, `middleware/{name}/` — is
`spec/base-plateau-extension` with its stack skills, each with a sample access variation point:

```
request ─▶ request log ─▶ answer failures ─▶ API middleware ─▶ route ─▶ command middleware ─▶ handler
           (fixed, the API's)                 (the API's list)           (the registry's list)
```

## Layout

Complete placement views: [Go](docs/layouts/go.md), [.NET](docs/layouts/dotnet.md),
[Python](docs/layouts/python.md), with [base capability ownership](docs/base-capabilities.md).


| Folder | Holds |
|---|---|
| `spec/` | what a plateau or variation point is and what it guarantees — stack-agnostic; names its stack skills in plain text |
| `{stack}/` | how it is built in that stack, with a runnable example and tests; links its `spec/` skill |

Every `{stack}/vp-*` skill holds `attach.allow`: the base example it attaches to and the base files it may change or delete. `test/check-vp-attach.sh` (run by `test/test.sh`) compares the examples and fails on any other edit.

**This rule is under question (owner, 2026-11-07).** It was made so that an agent applying several variation points does not have to guess in which order to edit one method several of them change. Kept too strictly, it bent the design of the dotnet database work: a store and Ardalis in the HTTP example, an invented aggregate, the mapping moved out of the module, all to leave base files untouched. Until it is revisited:
- When the natural code of a variation point changes a file of its base, change it, list it in `attach.allow`, and say so plainly in the change's description.
- When the rule pulls toward an unnatural structure, stop, name the conflict and both ways out, and decide with the owner on the spot.
- Ideas for the revision: edits several variation points make to one place in any order are harmless; edits that need an order are stages of the program's logic, so each may get a method of its own that the base calls in order (watch for a swarm of small methods), or a method marked by an attribute of its stage, the base calling the marked methods stage by stage.

`test/check-architecture-tags.py` validates feature types, scenario categories and
pytest registrations against the shared testing vocabulary; `test/test.sh` runs it.

Every `spec/` skill keeps its scenarios in `conformance/`, one folder per place of the code that runs them. Every stack skill names in `conformance.copy` where its example takes a copy of each folder: its own skill's, and those of the example it attaches to. `make conformance-sync` writes the copies; `test/check-conformance.sh` fails while one is missing or differs. A scenario of a mechanism only one stack has lives beside the copies as `{name}-in-{stack}.feature`.

A project takes one stack with a single `subpath` in `ai-skills.yaml` (`library/architecture/go`);
the `spec/` skills come along because every stack skill links its spec.

## Layer names per stack

| Layer | Go | Python | dotnet |
|---|---|---|---|
| Entity | `internal/domain/entity` | `src/{package}/domain/entity` | `src/Modules/{Module}/{Module}.Domain/Entities` |
| Domain service | `internal/domain/service` | `src/{package}/domain/service` | `src/Modules/{Module}/{Module}.Domain/Services` |
| Commands + handlers | `internal/command` (contract in `internal/command/pipeline`, middleware in `internal/command/middleware/{name}`) | `src/{package}/command` (contract in `src/{package}/command/pipeline`, middleware in `src/{package}/command/middleware/{name}`) | `src/Modules/{Module}/{Module}.Application/Commands` (command types in `{Module}.Commands`, command middleware in `src/Middleware/{Name}`) |
| API (entries) | `internal/api/{transport}`: `pipeline/` (fixed), `middleware/{name}/` (fixed request log and answer failures, an application's), `endpoint/` (`{Resource}Handler` per file), `routes.go` / `services.go` / `commands.go` (registration) | `src/{package}/api/{transport}`: `pipeline/`, `middleware/{name}/`, `endpoint/`, `routes.py` / `services.py` / `commands.py`; generated gRPC code in `src/{package}/gen/api/{contract}` | `src/App/App.Host/Api/{Transport}`: `Pipeline/` (fixed), `Middleware/{Name}/`, `Endpoint/` (`{Resource}Handler` per file), `Routes.cs` / `Services.cs` (registration) |
| API — shared by the entries | `internal/api/core/{entry,rpcstatus}` | `src/{package}/api/core/{entry,rpcstatus}` | `src/App/App.Host/Api/Core/{Entry,Errors,Hosting}` |
| Service | `internal/service` | `src/{package}/service` | `src/Service/{ApiServiceName}/{ApiServiceName}.Service`; consumer interface in `{Module}.Application/Services` |
| Infrastructure | `internal/infrastructure/{kind}` | `src/{package}/infrastructure/{kind}` | `src/Shared.Persistence` + `src/Infrastructure/{Store}/{Store}` for the own store; `src/Infrastructure/{Infra}/{Infra}.Abstractions` + `{Infra}` for other infrastructure |
| Client | `internal/client/{api}`; fixed code in `internal/client/core` | `src/{package}/client/{api}`; fixed code in `client/core` | `src/Client/{ApiName}/{ApiName}.Client`; fixed code in `Client/Core` |
| Composition root | `cmd/{app}/main.go` | `src/{package}/main.py` | `src/App/App.Host/Program.cs` (`RunAsync`) |
| Error kinds and the error with a kind (kind, message, cause) | `internal/shared/errorkind` | `src/{package}/shared/errors` (exceptions, the cause as `__cause__`) | `src/Shared/Errors` (the cause as the inner exception) |

## Variation points by application type

Application types are recorded with each capability in the [feature map](docs/feature-map.md)
and [VP map](docs/vp-map.md). Planned allowances are distinguished from implemented
lifecycle contracts, including the unresolved broker/CLI scope.

## Status

The [roadmap](docs/roadmap.md) is the single current/planned status view, with links
to actual Go/.NET/Python realizations and open decisions. It replaces the former
execution-step table. Current integration status does not imply publication in master.

## Library candidates

Code that is the same in every project and could become a library the agent only installs.
To be reviewed with the owner before any is created — agreed to revisit the whole list once the
variation points are formed (2026-10-18).

| Candidate | Where it lives now | Why a library |
|---|---|---|
| Go handler contract + startup entry (`Handler[TCommand, TResult]`, `HandlerFunc`, `Middleware`, `Decorate`, `logging.Middleware`, `startup.Run`, `ExitCode`) | templates of `base-plateau-in-go` | identical in every Go application; a variation point's middleware or entry point would import one stable package |
| Go HTTP entry point (`Endpoint`, `Server` with graceful stop, `LoadConfig`, docs routes, `proto.go` for a proto contract) | templates of `vp-http-api-in-go` | identical in every Go HTTP service except the module path and the contract's name; the docs routes could take the embedded spec as a parameter |
| Go gRPC entry point (`Call`, `Server` with reflection, panic recovery, graceful stop, `LoadConfig`) | templates of `vp-grpc-api-in-go` | identical in every Go gRPC service except the module path |
| Go CLI entry point (`Run`, `Command` over cobra, `--output`, usage errors as invalid) | templates of `vp-cli-api-in-go` | identical in every Go CLI except the module path |
| Go logging (`internal/logging`, `internal/logging/masked`: payload attribute, masked handler) | templates of `base-plateau-in-go` and `vp-logging-in-go` | identical in every Go application; one masking for all services |
| Go error kinds (`shared/errorkind`, `pipeline/errors.go` with `KindOf`, `api/rpcstatus`) | templates of `error-kinds-in-go` | identical in every Go application; a service would import the kinds and the table instead of copying them; the skill would keep only when to choose each kind |
| Testing tooling (`tools/testing`, `tools/normalize_*`, `tools/livingdoc`, `report-template`) | example of `solution-conformance-testing-in-go`; not copied into plateau or variation-point examples | ~2,000 lines copied into every real project; a version bump would update every project at once |
| dotnet fixed code (`Shared`: error kinds; `BuildingBlocks`: `AddCommandMiddleware`, `JsonLogProvider`, `LogAttr`, `RequestId`; `Middleware`: `LoggingMiddleware`; `Api/Core/Entry`, `Api/Startup`; `Api/Core/Errors/RpcStatus`, `Api/Core/Hosting/WebHost`, `Api/Http/Pipeline` with `ProtoJson`, `Api/Grpc/Pipeline`, `Api/Management`) | templates of `base-plateau-in-dotnet`, `error-kinds-in-dotnet`, `vp-http-api-in-dotnet`, `vp-grpc-api-in-dotnet`, `vp-health-in-dotnet` | no placeholder at all: one NuGet package (or two: `Shared` with no dependency, the rest over MediatR) |
| TaskBox | `taskbox-spec` published; `taskbox-go` code proven, not yet packaged | already decided as a library (ADR `contract-vp-realized-by-libraries`) |

## Decisions already implemented

The [decision index](docs/decisions.md) discovers active spec/stack ADRs and the
shared layer/client records. Each decision stays owned by its skill; stack
choices are not promoted into shared requirements.

## Decisions waiting for their variation point

See [planned work](docs/roadmap.md#planned-work) for the retained constraints and
next decisions. The old execution sequence is historical evidence, not a schedule.

## Decisions and open questions of the queued VPs

See [planned work](docs/roadmap.md#planned-work) and [open questions](docs/roadmap.md#open-questions).
These include queue claim transactions, cache composition under the prohibition
on service-to-service calls, SQLite limits, broker lifecycle and management metrics.

## Backlog

Open a task card for its context, source locations, scope, acceptance criteria,
checks and owner decisions. Read [shared execution guidance](backlog/README.md)
before taking a task. Ready tasks can be started; Needs decision tasks require
agreement on the named choice; Deferred tasks name their start condition.
The [roadmap](docs/roadmap.md) owns capability status; backlog cards own implementation/review tasks.

| Task | Status | Start condition |
|---|---|---|
| [Revise the attach rule](backlog/attach-rule.md) | Needs decision | Before the next VP changes a shared method |
| [Service-qualified namespaces in .NET](backlog/dotnet-namespaces.md) | Completed | Service namespace migration and owning ADR implemented; see task outcome |
| [Reconsider Client code organization](backlog/client-code-organization.md) | Needs decision | Boundary implemented; decide cross-module reuse and shared provider configuration on a concrete case |
| [Select middleware when building the chain](backlog/middleware-selection.md) | Needs decision | Investigation can start; agree the registration contract before migration |
| [Retire legacy client guidance](backlog/legacy-client-skills.md) | Deferred | Confirmed replacement of old catalogs and migration of their consumers |
| [Invalid loaded entity is a service failure](backlog/invalid-loaded-entity.md) | Ready | Can start independently |
| [Verify readiness on the health port](backlog/deployment-health-port.md) | Ready | Can start independently |
| [Review fixed-code library candidates](backlog/fixed-code-libraries.md) | Deferred | Owner review once the VP set is mature; former step-4 milestone |
| [Move common development guidance](backlog/develop-guidance-migration.md) | Deferred | Scheduled migration pass with per-skill destination/consumer inventory |
| [Align legacy .NET test-project locations](backlog/legacy-dotnet-test-location.md) | Deferred | Confirm surviving old-catalog artifacts and migration window |
| [Align Go API route guidance](backlog/go-api-route-guidance.md) | Deferred | Skill migration or an independently scheduled compatibility repair |
