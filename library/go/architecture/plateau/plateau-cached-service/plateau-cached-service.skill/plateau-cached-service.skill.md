---
name: plateau-cached-service
description: plateau-integrated-service plus a Redis-backed cache in front of the reputation lookup, shared across every inbound transport
whenToUse: when a Go web-service needs to avoid repeating an expensive lookup or external call, or reviewing whether a cache-store failure incorrectly fails a request instead of degrading gracefully
domain: skill
type: template
version: 20261012000000
tags:
  - skill/template/plateau
  - plateau/plateau-cached-service
  - stack/go
parent_plateaus:
  - "[[library/go/architecture/plateau/plateau-integrated-service/plateau-integrated-service.skill/plateau-integrated-service.skill.md|plateau-integrated-service]]"
created_by: []
standalone: true
registry:
  - "[[library/go/architecture/registry/cmd-service-main-go.md|cmd-service-main-go]]"
  - "[[library/go/architecture/registry/internal-config-config-go.md|internal-config-config-go]]"
  - "[[library/go/architecture/registry/repo-root.md|repo-root]]"
  - "[[library/go/architecture/registry/internal-domain-services-service-go.md|internal-domain-services-service-go]]"
  - "[[library/go/architecture/registry/docs-integration-api-contract.md|docs-integration-api-contract]]"
updated: 20261205
---

**Retired cache contribution.** The `solution-cached-db` instructions and their copies below are historical reference, not an available solution for new composition. Use the current Service catalog for new work; cache VP delivery remains planned. Other contributions in this legacy material await their own review.

# Goal
A Go web-service with no database, a real domain layer, structured logging, the full godog/coverage/mutation conformance gate, two inbound entry points (HTTP and gRPC), an outbound call to an external reputation service, and a Redis-backed cache in front of that lookup — repeated checks of the same URL, over either transport, hit the cache instead of re-calling the external service.

# Core Principles
- Ports-and-adapters: outbound dependencies are interfaces the domain declares; inbound adapters call the domain service's concrete type directly.
- `cmd/linkcheck/main.go` is the single composition root; reading it alone tells a reader everything the service does, including which inbound servers it runs and which outbound adapters (reputation client, cache) it dials.
- Every business rule is a Cucumber (godog) scenario, co-located with the package it tests — never a plain `_test.go` masquerading as the spec.
- `internal/api/grpc` is exactly as thin as `internal/api/http` — no business logic, only decode/call/encode; two or more concurrent long-running servers in `run()` are run via `errgroup.Group`.
- `internal/domain/interfaces` holds every outbound port (`ReputationChecker`, `ReputationCache`) — the domain never depends on an `internal/infrastructure/*` type or a third-party client type directly.
- Validation happens before the external call — an invalid URL never reaches the reputation service or the cache.
- Every field a port adds to the domain result must reach every inbound adapter present on the plateau.
- The cache port (`ReputationCache`) is narrow and business-named, exactly like `ReputationChecker` — never a generic `Cache` interface (see [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]]'s own ADR).
- A cache-store failure (Redis unreachable, a malformed cached value) degrades to computing the value normally — it never fails a request that would otherwise have succeeded.
- The cache is shared by construction: one domain-service instance, one cache field, every inbound adapter (HTTP, gRPC) benefits identically — there is no separate "HTTP cache" and "gRPC cache."

# Capabilities
- api
  - `GET /health` (liveness/readiness). `POST /v1/links/check` (HTTP) and `linkcheck.LinkCheckService/Check` (gRPC) both return `flagged`/`reason` alongside `url`/`normalized`; an unreachable reputation service maps to `503` (HTTP) / `codes.Unavailable` (gRPC), distinct from `400`/`codes.InvalidArgument` for a malformed URL.
- domain
  - `LinkCheckService.Check`: parses a URL, accepts only `http`/`https` schemes, lowercases scheme+host, leaves the path unchanged, rejects everything else via `ErrInvalidURL` — then asks the cache, falling back to `ReputationChecker` on a miss.
- integration
  - `ReputationChecker` port + `reputationclient.Client` gRPC adapter, translating `codes.Unavailable` into the domain's `ErrUnavailable` sentinel.
- caching
  - `reputationcache.Store` (Redis, JSON-encoded `Reputation` values, keyed `reputation:{normalized-url}`, no TTL). A hit skips `reputationclient.Client.CheckReputation` entirely; a miss computes normally and writes the cache afterward.
- testing
  - `make test-kind-unit`/`test-kind-mutation`/`test-report`/`test-and-report` — godog scenarios in `internal/domain/services/features/check.feature` and `internal/api/http/features/http_api.feature`, `go test -cover`, `gremlins`, and a `$TEST_REPORT_DIR/` report site.

# Usecases

## Check a URL over HTTP or gRPC
```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant srv as Server (http or grpc)
    participant svc as LinkCheckService

    Client->>srv: Check("HTTPS://Example.com/Foo")
    activate srv
    srv->>svc: Check(ctx, "HTTPS://Example.com/Foo")
    activate svc
    svc-->>srv: Result{Normalized: "https://example.com/Foo"}
    deactivate svc
    srv-->>Client: {url: "...", normalized: "https://example.com/Foo"}
    deactivate srv
```

## Invalid URL
`Check` returns `ErrInvalidURL` for anything that fails to parse, has no host, or uses a scheme other than `http`/`https`, before the cache or the reputation service is ever called; the HTTP adapter maps it to `400`, the gRPC adapter maps it to `codes.InvalidArgument`.

## A flagged URL
`reputationclient.Client.CheckReputation` returns `{flagged, reason}` on a cache miss; both `internal/api/http` and `internal/api/grpc` surface `flagged`/`reason` alongside `url`/`normalized`. An unreachable reputation service maps to `503` (HTTP) / `codes.Unavailable` (gRPC), distinct from the `400`/`codes.InvalidArgument` an actually-malformed URL produces.

## Repeated checks of the same URL
```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant svc as LinkCheckService
    participant cache as reputationcache.Store (Redis)
    participant rep as reputationclient.Client

    Client->>svc: Check("https://repeat.example.com")  (1st time)
    svc->>cache: Get("https://repeat.example.com")
    cache-->>svc: miss
    svc->>rep: CheckReputation(...)
    rep-->>svc: {flagged, reason}
    svc->>cache: Set("https://repeat.example.com", ...)
    svc-->>Client: Result

    Client->>svc: Check("https://repeat.example.com")  (2nd time, any transport)
    svc->>cache: Get("https://repeat.example.com")
    cache-->>svc: hit
    svc-->>Client: Result (rep never called again)
```
Verified for real: 3 HTTP requests for the same URL produced exactly one call to a throwaway fake reputation server (confirmed by that server's own call log); a gRPC request for the same URL immediately afterward also hit the cache.

# Structure
See `structure/` — this plateau's own copy of every file:
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-domain-interfaces.skill.md|package-domain-interfaces]] (extended: `reputation_cache.go`)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-domain-interfaces-reputation-cache.skill.md|file-domain-interfaces-reputation-cache]] (new)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-infrastructure-reputationcache.skill.md|package-infrastructure-reputationcache]] (new)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-infrastructure-reputationcache-store.skill.md|file-infrastructure-reputationcache-store]] (new)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-domain-services-linkcheck.skill.md|file-domain-services-linkcheck]] (extended: cache-aside wrapping + 2 new godog scenarios)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-cmd-service-main.skill.md|file-cmd-service-main]] (extended: dial the Redis cache)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-config-config.skill.md|file-config-config]] (extended: `RedisHost`/`RedisPort`/`RedisPassword`/`RedisDB`)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--repo-cached-service.skill.md|repo-cached-service]] (structure-table update only — `solution-cached-db` adds no `Repository` content of its own)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-api-http-docs.skill.md|file-api-http-docs]] (the spec and Swagger UI routes)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-api-http-protojson.skill.md|file-api-http-protojson]] (proto-JSON in and out, the canonical status table)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-docs-integration-api.skill.md|package-docs-integration-api]] (the service's own contract: `linkcheck.proto`, its generated spec, `embed.go`)
- [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-docs-integration-client.skill.md|package-docs-integration-client]] (the consumed reputation contract)
- Unchanged since `plateau-integrated-service`: [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-domain-services.skill.md|package-domain-services]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-api-http.skill.md|package-api-http]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-api-grpc.skill.md|package-api-grpc]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-infrastructure-reputationclient.skill.md|package-infrastructure-reputationclient]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-domain-interfaces-reputation.skill.md|file-domain-interfaces-reputation]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-infrastructure-reputationclient-client.skill.md|file-infrastructure-reputationclient-client]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-api-http-server.skill.md|file-api-http-server]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-api-grpc-server.skill.md|file-api-grpc-server]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-version-version.skill.md|file-version-version]], [[library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-logging-logger.skill.md|file-logging-logger]].

# Registry
Four intersections — see `registry/`. Three canonical without qualification; one genuinely interesting:
- [[library/go/architecture/registry/cmd-service-main-go.md|cmd-service-main-go]] (N=6; `cached-db` inserts before construction like `external-integration` did, no new restructuring)
- [[library/go/architecture/registry/internal-config-config-go.md|internal-config-config-go]] (N=6, purely additive across four plateaus running)
- [[library/go/architecture/registry/repo-root.md|repo-root]] (N=4, unchanged — `solution-cached-db` contributes no `Repository` delta)
- [[library/go/architecture/registry/internal-domain-services-service-go.md|internal-domain-services-service-go]] (N=3; the `{external-integration, cached-db}` pairing is **borderline-`FMC`, defused not by a `depends_on` edge but by `solution-cached-db`'s own Implementation file explicitly naming `solution-external-integration` and stating the merge rule** — read this entry, it's the most interesting registry finding in this catalog so far)
- [[library/go/architecture/registry/docs-integration-api-contract.md|docs-integration-api-contract]] (N=2: `solution-grpc-api` replaces the baseline's hand-written spec by the proto file)
- [[library/go/architecture/registry/internal-api-http-server-go.md|internal-api-http-server-go]] gained `solution-grpc-api` on 2026-10-12 — its two `FMC` pairings are resolved inside the extending solutions, see that entry.

# Ground truth
`examples/` evolved from `plateau-integrated-service`'s, verified:
- `go build ./...`, `go vet ./...` — clean.
- `make test-kind-unit` — 11/11 godog scenarios green (9 unchanged + 2 new), using in-memory stub `ReputationCache`/`ReputationChecker` — no network call in the unit-test suite.
- `make test-kind-mutation`/`test-report` — clean runs.
- **Full end-to-end runtime smoke test against a real Redis instance** (installed via `apt`, run manually — container init doesn't auto-start services) and a throwaway fake reputation gRPC server: 3 HTTP requests for the same URL → exactly 1 reputation-service call (confirmed by the fake server's own log and by `redis-cli get` returning the cached JSON) → a gRPC request for the same URL afterward also hit the cache.

API contract, verified 2026-10-12 after the move onto `api-develop` (issue #206):
- `make test-and-report` — green: 26 tests, 16 scenarios; the `generated` kind up to date; mutation 21 killed / 0 lived / 32 not covered, score 39.6%. The HTTP feature stubs the cache and the reputation port.
- Not re-run after the move: the runs against a real Redis and a fake reputation server — this dev container has no Redis.

To run it yourself: `cd examples && go mod tidy && make proto-gen && make build && make test-kind-unit`. Running the full server needs a reachable Redis (`REDIS_HOST`/`REDIS_PORT`) in addition to the reputation service.
