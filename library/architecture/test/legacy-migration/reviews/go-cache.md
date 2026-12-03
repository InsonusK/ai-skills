# Go cache — preserve work for future VPs

## Decision and boundary

**Preserve as future-VP reference.** No delivered current cache-storage VP or external-result-cache VP replaces this solution. Keep its eight source files and ADR unchanged, with the specific reusable behavior and limitations below discoverable from the two future task cards. This does not continue support of the old Go runtime or authorize its use as current architecture guidance. No new VP, ready status, legacy repair or deletion is delivered by this review.

Reviewed base: `dc2c4b3e57574b9a37a80d94fac656cb1c00df43` on `wp-legacy-migration`, 2026-12-03. Scope is **one solution**, plus the relevant cache behavior of its composed example. The example's whole plateau and the solution's domain-port/persistent-store/external-integration dependencies are not thereby reviewed or permanently retained.

## Sources read

All eight solution files were read, rather than classified from the entry skill's name:

| Source | Evidence inspected |
|---|---|
| [Entry skill](../../../../go/architecture/solutions/solution-cached-db.skill/solution-cached-db.skill.md) | Purpose, capabilities and hit/miss workflow |
| [Port decision](../../../../go/architecture/solutions/solution-cached-db.skill/adr/business-named-port-not-generic-cache.md) | Business-named typed port versus generic/byte cache |
| [Port template](../../../../go/architecture/solutions/solution-cached-db.skill/Implementation/internal/domain/interfaces/{cache-port}.go.create.md) | Miss result and fake substitution |
| [Service template](../../../../go/architecture/solutions/solution-cached-db.skill/Implementation/internal/domain/services/{service}.go.extend.md) | Cache-aside flow, fail-open reads and best-effort writes |
| [Adapter boundary](../../../../go/architecture/solutions/solution-cached-db.skill/Implementation/internal/infrastructure/{cache}/Package.create.md) | Redis isolation and dependency |
| [Redis adapter](../../../../go/architecture/solutions/solution-cached-db.skill/Implementation/internal/infrastructure/{cache}/store.go.create.md) | Miss translation, JSON, key prefix, client lifetime, no expiry |
| [Configuration](../../../../go/architecture/solutions/solution-cached-db.skill/Implementation/internal/config/config.go.extend.md) | Redis host/port/password/database settings |
| [Composition](../../../../go/architecture/solutions/solution-cached-db.skill/Implementation/cmd/{service}/main.go.extend.md) | Construction, injection and close on shutdown |

The representative example's [port](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/interfaces/reputation_cache.go), [external lookup contract](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/interfaces/reputation.go), [domain service](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/linkcheck.go) and [Redis implementation](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/infrastructure/reputationcache/store.go) concretize those templates. Its [scenarios](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/features/check.feature), [step assertions](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/test/check_steps_test.go), [fakes](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/test/world_test.go) and [runner](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/test/runner_test.go) establish the actual test boundary.

Comparison sources: current [feature coverage](../../../docs/service/feature-map.md), [VP map](../../../docs/service/vp-map.md), [base](../../../implementation/service/spec/base-plateau.skill/base-plateau.skill.md), [attach contract](../../../implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md), [PostgreSQL](../../../implementation/service/spec/vp-postgres.skill/vp-postgres.skill.md), [layer map](../../../../develop/core/app-layers.skill/app-layers.skill.md) and [API client](../../../../develop/core/api-client.skill/api-client.skill.md).

## Requirement comparison and receiving owners

| Old requirement or behavior | Current coverage / gap | Treatment and future owner |
|---|---|---|
| Cache storage is swappable and does not promise durability | Cache/Redis/InMemory have no current VP mapping. PostgreSQL supplies a persistent repository contract, not this optimization contract. | Preserve separation from durable data; use as input to **cache storage** admission/guarantee decisions. Do not copy fail-open behavior into TaskBox or another store that must retain work. |
| Typed, business-named port, adapter-owned serialization | Current app-layers already requires interfaces at service/client/infrastructure boundaries, and api-client already stops API DTOs at the service. Neither supplies a cache contract. | Preserve typed answers and hidden serialization as candidates for **cache storage**. Reassess the old port's placement and generic-versus-business interface decision under current layers; its ADR is historical rationale, not a new accepted VP decision. |
| A missing key returns `(zero, false, nil)`; Redis `Nil` stays inside adapter | No delivered current cache contract defines miss semantics. The detailed port and adapter agree on a boolean result. | Preserve as a concrete **cache storage** contract/test candidate. Do not confuse an expected miss with adapter unavailability or invalid serialized data. |
| Read cache first; hit skips the underlying lookup; miss computes then writes | `vp-cache-data` is planned, not implemented. Client emulators and repository test fakes do not provide this behavior. | Preserve for **external data cache**; its mechanism should be independent of Redis. The broader expensive-computation use case is evidence to assess, not automatic expansion of the external-API task. |
| Cache-read failure falls back to original lookup; write failure does not fail a successful lookup; origin failure still fails | Neither current delivered cache mechanism covers these guarantees. The domain service implements them; existing scenarios cover hit/write but not cache failures. | Preserve as **external data cache** policy/test candidates, scoped to optional caching. Explicitly decide observability, cancellation and time-budget behavior; do not convert every failure into a healthy result. |
| Every Redis key has a fixed cache prefix; JSON is inside the adapter | These mechanisms are absent from current delivered cache VPs. | Preserve for **cache storage** adapter design; method/input/tenant identity and serialized-value versioning remain design questions for the selected use cases. A fixed prefix alone is not a complete cache-key policy. |
| Redis settings, construction/injection and client close | Current base/attach contracts already own construction at the composition root and additive VP attachment. They do not deliver Redis settings/lifetime. | Preserve the Redis integration example for **cache storage**, but implement through current settings and attach surfaces; copying old mutation templates would violate the current assembly contract. |

This is the owner's “capability not implemented yet” case, with some general structural responsibilities already covered by current skills. It is **not evidence of a lost requirement in an existing cache VP**, because no such VP is delivered. Do not modify PostgreSQL or invent a new selectable VP merely to give the old source a replacement label.

## Limits to carry forward, not copy blindly

- **No expiration policy:** both the adapter template and concrete example call `Set(..., raw, 0)`. They provide no configurable TTL, invalidation, stale-answer policy or eviction contract. The [old variability map](../../../../go/architecture/variability-map.md) describes an InMemory option with per-entry TTL as **planned**; this Redis example does not deliver it.
- **Old topology:** the domain service directly depends on infrastructure ports under `internal/domain/interfaces`. Current app-layers uses a service boundary over infrastructure (apart from its own-store repository exception), and api-client separates client from API adaptation. Rebuild on those boundaries. A cached service wrapping another service would conflict with the current no-service-to-service rule.
- **Miss wording needs precision:** the entry skill describes an `ok bool` or a “not found” sentinel and explicitly says “never an error”; the detailed port selects `ok bool` and forbids an error sentinel. Preserve that concrete boolean contract as the candidate. Do not interpret the looser entry wording as permission to return a miss error.
- **Error isolation is incomplete:** the adapter boundary says no go-redis error type escapes, but `Get`/`Set` forward non-miss errors unchanged. A future adapter must define its outcomes and retain diagnostics according to current error contracts rather than claim this example already satisfies that rule.
- **Swap claim is too broad:** replacing Redis would also affect the old Redis-specific configuration and composition, not only its infrastructure directory. Preserve the consumer-facing separation without repeating “no change anywhere outside infrastructure.”
- **Coverage is partial:** the scenario fake always returns successful cache operations. It is not the InMemory delivery, nor does it test Redis miss translation, JSON corruption, actual Redis round trips, expiration, or cache read/write failures. The old checklist's proposed test cases are not proof those tests exist.

## Follow-up and architectural choice

[Cache storage](../../../docs/service/backlog/cache-storage-delivery.md) owns Redis/InMemory selection, storage guarantees, key/serialization, settings/lifetime and cache-store failure/miss outcomes. [External data cache](../../../docs/service/backlog/cache-data-delivery.md) owns per-operation eligibility, hit/miss flow, fail-open policy, TTL/stale behavior and composition with clients. Preserve these source inputs until those tasks have used or explicitly declined them; an eventual removal must account for both owners, not just Redis delivery.

**Open composition choice, deferred to the existing external-data-cache task:** a mechanism at an allowed client/service boundary or orchestration by a command/domain service may preserve the useful behavior; a wrapper service calling another service does not. Evaluate API-DTO versus consumer-result caching and cache-key inputs before choosing. This review recommends the existing two task owners over a PostgreSQL change; it does not select a new attachment API or settle whether storage variants need one or several VPs.

## Consumers, validation and acceptance

The old variability map still selects this solution for Redis; the composed [cached plateau](../../../../go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/plateau-cached-service.skill.md) and its structure carry its behavior. This PR changes none of them and does not certify the other plateau features. Retention in place keeps those historical references reachable; their eventual retirement needs a separate consumer decision. If another group retires the plateau before the cache tasks consume this work, preserve or rehome its useful cache-specific example/scenario evidence, or explicitly decline it; this does not require keeping the whole plateau. Stage-1 reference inventory is local evidence only; external published selections are unknown.

Ground truth: from the example root, `go test -count=1 -v ./internal/domain/services/test` passes all 11 existing scenarios (50 steps) against in-memory fakes with Go 1.26.11. This confirms the inspected hit/population example; it is not Redis runtime, current-VP equivalence, or failure-policy conformance evidence. No Redis server was exercised. Source/template/runtime files remain byte-for-byte unchanged.

This record is useful input for future VP delivery, not execution-only scratch. At WP closure retain or rehome it with its task backlinks. The migration WP remains open; this focused group's preservation disposition awaits owner review in its own PR.
