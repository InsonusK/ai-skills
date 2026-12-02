# Legacy migration review anchor

This is the proposed execution contract for [wp-legacy-migration](service/backlog/README.md#wp-legacy-migration), based on develop after completed refactoring and the three corrective packages. It refreshes the paused [PR #326](https://github.com/InsonusK/ai-skills/pull/326); that closed audit was never migration approval. **Review this anchor before any bulk migration.** Stage 1 changes audit evidence and task context only; every old source remains intact.

## Inventory and proposed scope

| Source root | Files | Skills | Proposed disposition |
|---|---:|---:|---|
| [common-workflow/architecture](../../common-workflow/architecture) | 130 | 15 | Migrate shared procedures and consistency guidance with owned support; adapt legacy client layering only with its consumers; retain the external TaskBox contract |
| [common-workflow/develop](../../common-workflow/develop) | 20 | 7 | Five procedures have proposed development homes; two client skills are conditional retirement candidates |
| [Go architecture](../../go/architecture) | 564 | 144 | Retain active deliveries until a specific guarantee and consumer comparison proves replacement |
| [.NET architecture](../../dotnet/architecture) | 767 | 214 | Retain unmatched contracts; migrate sibling test locations only for artifacts explicitly kept |
| [Python architecture](../../python/architecture) | 30 | 13 | Retain CLI/packaging contracts and ADR consumers until compatibility is demonstrated |
| [Angular architecture](../../angular/architecture) | 1733 | 286 | Retain active family contracts at existing paths; no Service replacement or new kind invented |
| [Ansible architecture](../../ansible/architecture) | 15 | 1 | Retain role-variable/secret contracts at existing paths; no Service replacement invented |

The reproducible inventory covers **3259 files, 680 skill entry points and 720 ownership units**. Each file has exactly one owner, SHA-256 and one disposition: `retained-reference` (including active retained deliveries), `procedure-to-migrate`, `implementation-to-replace` (comparison candidate, not proven supersession), or `history-to-preserve`. Every unit records a proposed destination/treatment, reason, existing replacement candidates, required proof and consumer set. **No removal is eligible.** Read the [machine index](../test/legacy-migration/inventory.json) with its declared path/policy tables and per-root shards, or query one expanded unit with the [audit tool](../test/legacy-migration/README.md).

## Invariants for every later stage

1. Preserve the established Service feature model, declared kinds and delivery/readiness facts. A planned VP or a similarly named skill proves no replacement. Missing Redis/TaskBox/messaging, .NET identity/validation and Python packaging guarantees remain retained contracts or their existing bounded future work, not new implementation scope here.
2. A move preserves a skill's identity, semantics, owned support and ADR provenance; repair relative/root links, imports, generator inputs, scripts, templates and sync selections atomically. Follow `skill-design`, `skill-content`, `skill-tags` and this repository's `library-layout`; edit published sources only.
3. Keep mechanical moves, semantic repairs, test-layout migration and ADR metadata normalization in independently validated stages. A stage may change at most **150 paths**, counting a move as deletion plus addition and including consumer repairs. Repartition before work if the smallest proposed stage exceeds this limit.
4. A deletion requires an accepted per-unit disposition, a delivered replacement or explicit approved retirement, migrated required consumers, published-path policy and verification of affected deliveries. Zero local links does not prove zero external users.
5. Retain active Angular/Ansible families and unmatched backend/CLI contracts without fictitious replacements. Keep historical ADRs and audit provenance reachable; audit/tooling references can still require repair.
6. Normalize only confirmed accepted surviving ADRs after the agreed transition. Preserve historical status; do not approve unresolved proposals through metadata cleanup.

## Proposed owners and bounded stages

| Stage / review question | Proposed artifacts and consumer repairs | Verification / dependency |
|---|---|---|
| 1 — agree the migration contract | New anchor, development map, scanner, inventory shards, checks and review manifest; modify retirement card and documentation entry points | Complete source/consumer inventory, scanner regressions, repository checks; owner reviews this PR before dependent work |
| 2 — move shared authoring procedures | Move existing solution/plateau/design skills to `library/architecture/authoring/`, preserving names and owned references/templates; repair current and retained consumers plus sync/generator inputs | Split by dependency closure under 150 paths; no VP-map redesign; approved path policy required |
| 3 — move application-development procedures | `workflow-consistency-design` to `develop/core`; `api-develop`, `solid-decomposition`, `verify-current-apis` to `develop/core`; Go extension to `develop/go` after its repair | Per-skill [source/destination map](../test/legacy-migration/development-map.json); build context/generated assets/ADR links preserved; sync and affected example checks |
| 4 — repair Go routes and logging contracts | Endpoint-owned Go `Routes`, shared served/OpenAPI equality and native operation pin; separately reconcile old logging severities with current error/logging owners | Inventory old server-owned consumers first; negative route/spec and simultaneous-change tests; no duplicate `ContractRoutes` adapter to appease old prose; semantic repairs precede moves that consume them |
| 5 — migrate retained consumers and .NET test layout | Per-unit guarantee/consumer matrix, client migrations to `api-client` and stack VPs; sibling `.Tests` projects for the explicitly retained .NET set | Choose retained .NET artifacts before relocating tests; partition by buildable composition under 150 paths; build/test affected templates/examples, including project references and timeout/emulator behavior |
| 6 — retire verified redundant sources | Remove only individually cleared legacy client/layering/implementation sources; repair remaining references, selections and catalog views | No unresolved required consumer, approved compatibility policy and per-removal evidence; uncovered mechanisms stay retained |
| 7 — normalize surviving ADR metadata | Only the active accepted records covered by the existing normalization card; regenerate decision index and add the scoped regression gate | Agreed transition complete, survivor classification accepted; metadata-focused diff, history preserved |

Stages 2–5 may be reordered into independent slices; a dependent slice starts only after the owner merges its prerequisites into the package branch. These are review questions, not seven pre-authorized large PRs. Exact path lists and budgets must be recorded before each implementation slice. See the [stage manifest and artifact plan](../test/legacy-migration/STATUS.md).

## Decisions requiring owner review

| ID | Recommendation | Trade-off / alternative |
|---|---|---|
| F1 — published-path compatibility | Use a staged compatibility window: retain old published entry paths until each destination, consumer repair and release cutover is approved. Do not copy the same skill identity into two selected locations. | An immediate breaking move is smaller, but external YAML subpaths and relative dependencies are unknown. This audit cannot discover all consumers in other repositories. A concrete cutover/release policy is required before the first move. |
| F2 — retained scope and owners | Keep Angular/Ansible and unmatched backend/CLI bundles active at current paths; move shared authoring under `architecture/authoring` and application consistency under `develop/core`. | This package can migrate shared guidance and proven consumers without implementing every future VP. Retiring a whole backend tree instead requires a separate complete guarantee/replacement plan. |
| F3 — semantic reconciliation | Repair Go guidance for the adopted endpoint contract, isolating any necessary surviving server-owned recipe; reconcile logging before moving its source. | A mechanical relocation alone keeps contradictory instructions. The current Go route/test contract is already decided; only the treatment of retained consumers and any actual logging policy change need review. |

The [.NET test-location](service/backlog/legacy-dotnet-test-location.md), [client retirement](service/backlog/legacy-client-skills.md), [development migration](service/backlog/develop-guidance-migration.md), [Go route](service/backlog/go-api-route-guidance.md) and [ADR normalization](service/backlog/normalize-adr-status.md) cards retain ownership of their work. Their acceptance criteria are not replaced by this plan.

## Evidence and limits

The scanner rebuilds Markdown/wiki links, imports, literal path/name mentions and ancestor directory sync selections across tracked source/config/templates. Every reference keeps source, line, syntax and source role; a name mention is a review lead, not proof of executable use. Full references are reproducible through `--consumers`/`--export`, with their count and fingerprint checked in the index. Generated copies and this audit's own artifacts are excluded as independent consumers.

Current consumers include the Service model generator's canonical feature reference, command/UoW consistency contracts, Go HTTP instructions and Python packaging ADR links. The old `vp-diagrams` treeView conflict recorded in PR #326 is already resolved; it is not an open migration decision. Candidate discovery follows today's kind registry into `implementation/service/{spec,stack}`.

The root sync selects published `master` design guidance; the test sync selects local catalogs. These are distinct selection contexts. Remote content and external repositories' selections were not inventoried. Structural checks and an explicit retention proposal do not certify behavioral equivalence or mark the package completed. Commands, results, audit findings and remaining prerequisites are recorded in [STATUS.md](../test/legacy-migration/STATUS.md).
