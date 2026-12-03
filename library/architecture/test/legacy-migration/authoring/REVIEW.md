# Stage 2a — decide old authoring contracts

The owner accepted the execution anchor in PR #355, including the semantic-review correction #356 and closure step #357. This is the required decision artifact before stage 2b implements changes. Review the recommendations below, then query any exact clause or source consumer in the checked ledgers. **All decisions remain proposed; no old source is deletion-ready.**

## Recommended outcomes

| Old skill | Current authoring decision | Physical treatment and surviving responsibility |
|---|---|---|
| solution-create | Remove obsolete procedure from current Service authoring | Use architecture-vp-create and shared design/code-delivery owners. Hold old entry/templates for required legacy generation and the live external contract-VP ADR. |
| solution-update | Merge the explicit consumer-propagation obligation into architecture-vp-create, retire the old current-authoring entry | Trace changed fixed support, templates, prerequisites and dependents; do not reproduce the old generated structural-skill chain. Legacy holds still apply. |
| plateau-create-by-solutions | Rewrite required foundation authoring as proposed architecture-base-create | Create/change a family's executable baseline and extension surface; do not translate old Solution assembly, parent union or per-element structure skills into the new model. |
| plateau-update-by-solutions | Rewrite base/extension lifecycle and impact checks under the same proposed base owner | Include attached consumers, templates and contract scenarios; retain old maintenance closure while it remains required. |
| plateau-component-create | Merge real optional-capability integration guarantees into current VP authoring | Remove the separate Component taxonomy and blanket own-project/no-Solution-dependency restrictions from current guidance; use actual prerequisites and ownership. |
| solution-plateau-hierarchy | Remove the old current-authoring identity test | Explain current kind/foundation/choice/spec/realization roles through their owners; keep old metadata interpretation only for retained artifacts. |
| feature-map-create | Merge only missing scope/selector/semantic-deduplication details into architecture-feature-map-create | Keep reviewed family capabilities; retain canonical reference paths and their accepted ADR until a separate path decision permits a move. |
| variability-map-create | Merge/rewrite useful choice, shared-guarantee and evidence rules into architecture-vp-map-create | Retain common reference contracts. Old maps allow planned chosen realizations; preserve today's independent spec/stack readiness without the old mandatory draft-Solution/delta pass. Rewrite the old Migration flag as explicit deployed variant-transition/data/configuration compatibility, not editing scope or an automatic No. |
| delta-conflict-detection | Rewrite useful ownership/collision checks under current VP integration and validation owners | Drop fixed classifier/resolver-Solution/registry machinery from current authoring. Preserve existing attach behavior and defer unadopted policy to wp-composition. |
| plateau-map-create | Remove current combinatorial enumeration/coding procedure | Current documentation validation owns derived consistency. Retained old code registries and lineage still explain their legacy consumers. |
| plateau-map-creation-workflow | Remove the always-loaded orientation skill; merge useful entry-point guidance into current authoring README | Do not require the old feature → Solution/delta → plateau enumeration pipeline for new work. Hold its old maintenance references until migrated. |
| vp-diagrams | Retain the current contract and identity; mechanically relocate after consumer repair | The current concept/example/real-file/treeView contract is already adopted. Run permanent Mermaid, participant and sync checks with the move. |

The checked proposal covers 12 old skills, 145 named clauses, all 122 files, 961 reference records and 155 files with consumer/reference hits; those hits include historical and name-only evidence, not 155 proved runtime dependencies.

The complete [clause map](decisions.json) assigns every old named rule a current owner or an explicit retirement reason. `already-covered` requires no copied rule; `merge` adds a specific missing obligation; `rewrite` changes representation/scope with a stated intent; `retire` drops obsolete current policy; `retain` preserves the modern diagram contract. Every clause is fingerprinted against the actual source, and non-rule sections are explicitly tied to the selected outcome. The [asset ledger](assets.json) independently classifies every old file rather than treating an obsolete entry point as permission to delete its folder.

## Three decisions to accept with this stage

**G1 — a distinct base lifecycle procedure.** Recommend architecture-base-create for creating/changing an already admitted family's foundation and extension surface, including selected stack realizations. It owns observable baseline guarantees, composition/extension boundaries, owned files, runnable proof and affected attached consumers. Kind admission manages the registry/maps; VP delivery consumes an admitted selectable choice. Extending either as the universal base owner would introduce a false trigger or precondition. A library-artifact family must not inherit Service startup commands, runners or command registries. The new skill is a proposed destination, not an existing delivered contract; its own ADR and examples belong to a later semantic PR.

**G2 — stable reference ownership before relocation.** Recommend retaining the canonical feature reference and accepted service-reference-with-cli ADR at their current paths during this WP. That ADR explicitly keeps the historical reference path stable; catalog.json, the generator and decision discovery consume it. A future move needs an explicitly reviewed superseding ownership/path decision and consumer repair. The current feature procedure can absorb missing modeling rules without silently overriding that decision. Keep common TaskBox/Inbox/Outbox contracts, the Inbox status-key security ADR and the active external contract-VP library decision; planned current VPs do not supersede them.

**G3 — current authoring versus physical legacy holds.** Recommend replacing this repository's current authoring selection with the accepted current owners, while restricting retained obsolete procedures/support to legacy maintenance only. Angular/old backend catalogs and dynamic stack-template selection are real consumers. Do not delete those dependencies or redirect them to a Service-only authoring contract. First implement the scoped maintenance/current-selection boundary and prove sync; defer physical removal until every required consumer/owned asset has an accepted replacement or retention owner and a concrete published-path cutover is approved. Change a published selection only after its chosen source revision contains the destinations; local sync does not prove remote master has them. Existing external selection paths remain unknown; this stage neither approves a breaking cutover nor creates duplicate skill identities. Removing all old creators immediately would require a separately agreed migration of retained families.

## Exact consumer and asset obligations

Run from the repository root:

```sh
python3 library/architecture/test/legacy-migration/authoring/check.py
python3 library/architecture/test/legacy-migration/authoring/test_check.py
python3 library/architecture/test/legacy-migration/authoring/check.py --skill solution-create
```

[Evidence index](evidence.json) declares all reference and consumer shards, counts and the full reference fingerprint. Relative JSON paths are resolved as well as Markdown/wiki/import references; catalog.json explicitly records both canonical feature_reference bindings, and the frozen Mermaid migration manifest remains historical evidence. Each reference keeps its target, source line and syntax; every consumer file has a source fingerprint and explicit treatment category. A mention is a review lead, not proof of executable use. Ancestor directory sync selections and internal legacy links are included. Dynamic template selection is covered by the exact asset ledger and the retained entry-point obligations even when no literal direct link exists.

The consumer categories require distinct actions: repair actual current inputs and script paths; migrate selection/scope inputs at the agreed version cutover; keep retained-family and old-procedure closure; inspect decision context instead of rewriting history; and distinguish historical data/name-only mentions from active instructions. A frozen snapshot is not silently rewritten into a claim that the original run consumed new paths. Scripts under agent/test can still validate a surviving contract and therefore cannot be classified as temporary from their directory alone.

## Bounded implementation after owner acceptance

1. Establish the proposed base lifecycle owner and the exact missing current-rule corrections in semantic PRs, with owning ADRs and meaningful generic-family/Service fixtures. Do not resolve wp-composition or implement missing runtime VPs.
2. Implement the accepted legacy-maintenance/current-selection boundary and prove consumer closure. Record exact paths and compatibility inputs before authoring; split independently valid slices below the 150-path budget.
3. Repair/rehome the modern diagram contract and actual current consumer inputs in a separate mechanical slice. Stable feature reference relocation is excluded unless G2 is explicitly superseded.
4. Perform only individually cleared source removals later. Keep stage-8 temporary-file cleanup, actual task/WP status updates and final acceptance distinct from this proposal.

Refresh derived shards with `check.py --write` only after a reviewed source/consumer change; curated source/clause hashes and decisions are not automatically accepted or rewritten. Mechanical coverage and resolved owners do not prove semantic equivalence, which the separate review must assess.

The [stage record](STATUS.md) owns validation and the merged-stage manifest. The existing [retirement task](../../../docs/service/backlog/legacy-architecture-retirement.md) owns requirements. The [execution anchor](../../../docs/legacy-architecture.md) remains the package contract; this artifact makes stage 2a's decisions concrete without declaring stage 2b or the WP complete.
