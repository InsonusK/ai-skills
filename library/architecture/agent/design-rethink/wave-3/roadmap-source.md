# Historical roadmap evidence

Snapshot of the owner-reviewed parent after PR #316, commit `a67288b52d3d34d9e6a913bd68ffc33864479541`. This is immutable evidence for catalog admission, not a second current roadmap. Current status and next decisions belong to [the generated roadmap](../../../docs/service/roadmap.md). Do not update this snapshot when a planned VP is implemented.

## Variation points by application type

| Variation point | Service | CLI |
|---|:-:|:-:|
| CLI API | — | ✅ |
| HTTP / gRPC API | ✅ | — |
| Health (management port) | ✅ | — |
| Logging (payload, masking, request id) | ✅ | ✅ |
| Kafka / RabbitMQ listener, producer | ✅ | ⏳ allowed, not built |
| DB, HTTP / gRPC client | ✅ | ✅ |
| TaskBox, Inbox, Outbox | ✅ | — |

## Status

The table describes the current architecture integration branch. A completed PR into an intermediate branch reaches users only after the integration branch is merged into develop and then master. Empty cells mean planned work, not a failing or deliberately skipped implementation. Shared specifications for row version and external id exist before their stack implementations.

| Step | Content | Go | dotnet | Python |
|---|---|:-:|:-:|:-:|
| 1a | base plateau (on `app-layers`) | ✅ | ✅ | ✅ |
| 1b | API: HTTP (`vp-http-api`) | ✅ | ✅ | ✅ (FastAPI) |
| 1c-1 | API: gRPC (`vp-grpc-api`) | ✅ | ✅ | ✅ (grpc.aio) |
| — | error kinds (`library/develop/core/error-kinds`) | ✅ | ✅ (exceptions) | ✅ (exceptions) |
| — | health (`vp-health`, `:8081`) + one runner for every entry point (`entry.RunAll`) | ✅ | ✅ | ✅ (asyncio, no dependency) |
| 1c-2 | HTTP form of a gRPC contract (`vp-http-api`, proto mode) | ✅ | ✅ | ✅ |
| 1d | API: CLI (`vp-cli-api`; Go cobra, dotnet System.CommandLine, Python click) | ✅ | ✅ | ✅ |
| — | logging: one logger, payload attribute, base handler drops it; every entry point logs its calls; `vp-logging` masks and writes the payload | ✅ | ✅ (masked payload) | ✅ |
| — | extension of the base (`base-plateau-extension`): command registry, middleware lists for commands and entries, one directory per middleware, sample access VP | ✅ | ✅ | ✅ |
| 2 | clients (`develop/core/api-client`): HTTP (`vp-http-client`), gRPC (`vp-grpc-client`) | HTTP ✅, gRPC ✅ (buf managed mode, bufconn mock; one `client/core/outcome` for every transport) | HTTP ✅, gRPC ✅ (one `Client.Abstractions` for every transport; mock through a call invoker) | HTTP ✅ (httpx2, `MockTransport`; one `outcomes.py` for every transport), gRPC ✅ (`grpc.aio`, the mock on a loopback server) |
| 2b | client retry (`vp-client-retry`): client middleware list in every client, operations marked retryable, `{API}_RETRY_ATTEMPTS`/`_BACKOFF` | ✅ | ✅ (`Client.Pipeline`; the wait ends with the caller's cancellation) | ✅ (`core/pipeline`; the cancellation passes through) |
| 3 | PostgreSQL (`vp-postgres`): repositories and specifications, a selector in the rows form, migrations, `DATABASE_DSN`, shared scenarios at `TEST_DATABASE_DSN` | ✅ (GORM, goose SQL migrations checked against the rows, `cmd/migrate`) | ✅ (EF Core over domain entities, Ardalis repositories, `App.Migrate`, one scope per command through `ScopedSender`; CLI example) | ✅ (SQLAlchemy 2 async on asyncpg, Alembic migrations checked by `alembic check`, `todo-migrate`) |
| 3b | unit of work (`vp-unit-of-work`): one transaction per outermost command, opened on the first write, no change to a repository | ✅ (a GORM plugin through `Database.Use`, a savepoint per write; nested commands join through the context) | ✅ (a `SaveChanges` interceptor, `WriteAsync` for statements past it; nested commands and notification handlers join through the scope) | ✅ (a router of connections through `Database.use`, the unit in a context variable, a savepoint per call) |
| 3c | row version (`vp-row-version`): engine `xmin`, compared by the base repository; CompleteItem demonstrates an update under the caller's version | ✅ (GORM; HTTP example) | ✅ (EF Core; CLI example) | ✅ (SQLAlchemy; HTTP example) |
| 3c-next | table classification: external identity (`vp-external-id`, caller UUID v7 as key); edit timestamps (`vp-edit-timestamp`) | external-id spec only | external-id spec only | external-id spec only |
| 3d | a repeated request (`vp-idempotency`): header `Idempotency-Key`, a table of keys with the stored answer, in front of the command | | | |
| 4 | TaskBox, Inbox, Outbox | | | |
| 5 | SQLite (`vp-sqlite`): one more persistent DB of step 3, an SQLite file - the driver per stack, the file's path setting, the same migrations and stores; fits a CLI that keeps its data between runs, and an application with an API within its limits (below) | | | |
| 6 | data cache (`vp-cache-data`): DB and client capabilities; composition unresolved because the earlier wrapper-service proposal conflicts with the service-to-service prohibition | | | |

## Library candidates

Code that is the same in every project and could become a library the agent only installs. To be reviewed with the owner before any is created — agreed to revisit the whole list once the variation points are formed (2026-10-18).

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

## Decisions and open questions of the queued VPs

| VP | Decided (2026-10-29) | Left to the VP |
|---|---|---|
| TaskBox, Inbox, Outbox | A worker claims rows with `FOR UPDATE SKIP LOCKED`, and the claim opens its transaction itself: a unit of work opens one on the first write, and a lock taken before it ends with its statement, so two workers take the same row (checked on PostgreSQL 17.5, 2026-11-01) | how the claim fits `vp-unit-of-work` |
| `vp-cache-data` | Earlier proposal: a wrapper behind the client service's interface caches selected methods; this proposal requires revision under the current service-to-service prohibition | composition consistent with app-layers without service-to-service calls; cacheable-method marking and key shape |
| `vp-cache-data` | What is cached and for how long, and whether expired data answers while the API is unavailable, depend on the business case of each method: the VP gives the mechanism, the application decides per method | the default settings, if any |
| `vp-sqlite` | One more kind of persistent DB, not limited to CLI applications; its skill states the limits for an application that serves an API: the DB is not shared between pods and is lost when the container restarts without a volume. A VP of its own beside `vp-postgres`, replacing its infrastructure project | the driver per stack (Go `modernc.org/sqlite` without cgo, dotnet `Microsoft.Data.Sqlite`, Python `sqlite3`) |

## Decisions waiting for their variation point

Agreed with the owner; written into the variation point's skill and ADR when it is built.

| Decision | Goes to | Agreed |
|---|---|---|
| **In-process notifications in Go** (the counterpart of MediatR notifications), joining the command's unit of work. | DB (step 3) | 2026-10-17 |
