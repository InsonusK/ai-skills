# Stage 2a — current authoring and backend retirement

The owner clarified the implementation boundary on 2026-12-03: **old Go/.NET/Python implementations are discontinued and will be removed. Angular and Ansible are outside that removal scope.** The earlier proposal to maintain the old backend implementations or prove equivalent replacements is withdrawn. The supported Service authority is library/architecture/implementation, currently implementation/service/{spec,go,dotnet,python}; worktree paths are local checkouts, not published architecture paths.

## What the clarification changes

- Delete library/go/architecture, library/dotnet/architecture and library/python/architecture with their examples, templates, tests, registries and private tooling. Their mutual references disappear with the bundles and do not require consumer migration.
- Migrate only actual surviving dependencies of the current catalog and other supported sources. A current feature-model reference, useful shared rule or accepted requirement is distinct from an old implementation; extract/rehome it under a current owner as needed.
- Do not maintain a backend legacy profile, relocate old .NET test projects, build old solutions or require new VPs to match unsupported implementations before deletion. Missing current capabilities remain in their separate delivery workpackages.
- Preserve Angular/Ansible independently. A shared procedure/template kept for Angular must have a concrete supported consumer or dynamic selection obligation; it is not a reason to preserve backend templates or implementations. A mere name mention remains a review lead.
- Repair active sync/validation inputs and surviving links before bounded deletion slices. Keep obsolete implementation history in Git rather than a live compatibility tree; no implicit external support window or shim is introduced.

## Authoring decisions

The [clause map](decisions.json) still covers all 12 old design skills and 145 named clauses. It proposes current owners and exact merge/rewrite/remove/retain outcomes; the implementation-retirement decision does not restore the old Solution/Plateau authoring model.

| Old source | Current authoring outcome | Removal/extraction rule |
|---|---|---|
| solution-create, solution-plateau-hierarchy | Replace obsolete backend authoring with current VP/design owners | Remove backend-only templates and uses. Inspect any actual shared Angular dependency separately; do not create a backend maintenance profile. |
| solution-update | Merge explicit surviving-consumer propagation into current VP authoring | Retiring backend consumers are deleted, not migrated. |
| plateau-create-by-solutions, plateau-update-by-solutions | Proposed architecture-base-create for current foundation/extension lifecycle | Do not reconstruct old Solution assembly, parent-union generation or structural skills. Delete backend artifacts with their trees. |
| plateau-component-create | Merge real optional-capability integration guarantees into current VP authoring | No current Component taxonomy or blanket project/dependency restrictions; supported Angular references need their own applicable interpretation. |
| feature-map-create | Merge missing current modeling rules | Preserve the live canonical feature reference/ADR independently of rejected backend code; repair or rehome its transitive inputs. |
| variability-map-create | Merge/rewrite useful current choice, readiness and transition rules | Old backend common-map support is not kept merely because retiring maps reference it. Preserve only specifically needed current requirements. |
| delta-conflict-detection | Rewrite useful current ownership/collision checks | No fixed classifier/resolver machinery for current Service. Retain a shared Angular dependency only on its own evidence. |
| plateau-map-create, plateau-map-creation-workflow | Drop obsolete current enumeration/coding/pipeline guidance | Backend-only codes, lineage, examples and workflow inputs can retire together. Any actual supported Angular dependency is a separate scope. |
| vp-diagrams | Retain and mechanically relocate the modern current contract | Repair current authoring/validation consumers and run current Mermaid/participant checks. |

## Remaining authoring proposal and existing constraints

**G1 — proposed base lifecycle owner.** architecture-base-create would create/change an admitted family's foundation and extension surface, including selected stack realizations, ownership, runnable proof and impact checks. Kind admission and selectable-VP delivery have different triggers. Keep generic family bindings; Service startup/registry guarantees stay in the Service base, not every family. This new skill and its owning ADR are not yet authored.

**G2 — live shared inputs.** The canonical feature reference and service-reference-with-cli ADR are current model/generator/index inputs, with an accepted path-stability requirement. Preserve their current meaning/path or separately justify and repair a rehome; none of that requires retaining a Go/.NET/Python implementation. The asset ledger separates current inputs, extractable requirement context, supported-family dependencies and obsolete support. The current roadmap retains the prior TaskBox library decision, so extract that boundary/provenance without retaining old delivery code or requiring extraction of other mechanisms. The Inbox status-key decision can be preserved as current planned-task requirement context without preserving an old Inbox delivery or claiming implementation readiness.

**G3 — settled backend scope.** The owner has authorized retirement of the three old backend trees, not Angular/Ansible. This is a scope binding, not another request to approve backend retirement. Only surviving current/supported dependencies need extraction or repair. No replacement/equivalence proof or old test-project maintenance is required.

## Checked ledgers and commands

[The asset index and its named shards](assets.json) give an explicit action, destination and source hash for every one of the 122 design files. The [evidence index](evidence.json) declares all reference/consumer shards and their fingerprint. Consumers inside retiring backend roots are classified for removal even when their old role is script, ADR or historical log. Current catalog.json bindings are explicit; the frozen Mermaid migration manifest remains historical evidence. References and name-only mentions are not all runtime dependencies.

```sh
python3 library/architecture/test/legacy-migration/authoring/check.py
python3 library/architecture/test/legacy-migration/authoring/test_check.py
python3 library/architecture/test/legacy-migration/authoring/check.py --skill solution-create
```

Regenerate derived shards with --write only after reviewed source/consumer changes. Coverage/owner/link checks do not prove semantic equivalence; this WP no longer requires equivalence for rejected implementations. This stage remains a decision/check artifact, not the deletion wave itself; per-slice readiness still verifies exact paths and surviving dependencies.

## Bounded implementation

1. Implement approved current authoring changes and the proposed base lifecycle owner with owning ADRs and meaningful current-family fixtures.
2. Extract/repair surviving current and supported-family inputs; remove unsupported roots from active selections. Do not repair obsolete backend test layouts or keep server-owned route recipes for discontinued Go examples.
3. Delete the scoped backend trees and backend-only support in separately reviewed slices below 150 changed paths, validating the supported tree and actual remaining links/selections. Internal retiring references are not live-dependency blockers.
4. Normalize surviving accepted ADR metadata, then execute stage 8: remove execution-only files, check the cleaned tree and update actual task/WP/backlog acceptance.

The [stage record](STATUS.md), [retirement task](../../../docs/service/backlog/legacy-architecture-retirement.md) and [execution anchor](../../../docs/legacy-architecture.md) record the current scope. Historical evidence remains dated; its earlier backend-retention recommendations are superseded by this owner clarification.
