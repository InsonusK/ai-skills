# Legacy architecture: audit and migration plan

The old architecture directories still contain active contracts that the current Service catalog does not fully replace. This audit identifies what must survive, what can be relocated and what needs behavioral migration before removal. It does not declare the old tree obsolete or add new repository kinds.

## Scope

| Existing root | Tracked files | Skill entry points | Finding |
|---|---:|---:|---|
| [common-workflow/architecture](../../common-workflow/architecture) | 127 | 15 | Shared authoring/reference contracts remain consumed by both old and current catalogs |
| [angular/architecture](../../angular/architecture) | 1733 | 286 | Monolith, federation host, embeddable remote and design-system library have no current-family replacement |
| [ansible/architecture](../../ansible/architecture) | 13 | 1 | Role-variable precedence and separate SOPS secret chain have no equivalent delivery |
| [dotnet/architecture](../../dotnet/architecture) | 767 | 214 | Overlap exists, but MediatR/validation/identity and composition guarantees differ |
| [go/architecture](../../go/architecture) | 564 | 144 | Redis, TaskBox and messaging/outbox coverage is not delivered by the new catalog |
| [python/architecture](../../python/architecture) | 30 | 13 | Old argparse/packaging contracts are not a proven drop-in replacement by Click-based CLI |

Total: 3234 tracked assets and 673 skill entry points. Every file, including supporting templates, examples, diagrams, active/archived ADRs and audit/tooling assets, has one owner and a disposition in the [machine inventory](../agent/design-rethink/wave-5/inventory.json). Counts describe source assets, not implementation readiness.

## Dispositions

- `retained-reference`: retain the reviewed reference or explicitly identified active contract; Angular/Ansible entries in this class are active deliveries, not archival examples.
- `procedure-to-migrate`: reusable authoring or foundational guidance with a proposed new owner; preserve behavior and owned support during relocation.
- `implementation-to-replace`: a comparison/migration candidate; the name does not assert that it is already superseded or safe to remove.
- `history-to-preserve`: archived decisions and audit/tooling evidence retained with its owner; an agent script may still have an active tooling consumer.

The inventory records proposed destinations, existing candidate paths, missing proof and incoming tracked references. A candidate is never a replacement certificate. No audited unit is eligible for removal in this stage.

## Contracts that block blanket retirement

| Contract / source evidence | Required treatment |
|---|---|
| [Shared solution/plateau pipeline](../../common-workflow/architecture/design/plateau-map/plateau-map-creation-workflow.skill.md) | Preserve variability realization, delta registry, plateau assembly and lineage; the new VP-map procedure does not replace those semantics |
| [Canonical Service reference](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md) | Keep the reviewed hierarchy, Common/testing, typed storage/task prerequisites and CLI extension; migrate with its owner and current generator consumers |
| [Cross-system consistency design](../../common-workflow/architecture/core/workflow-consistency-design.skill/workflow-consistency-design.skill.md) | Current command/UoW contracts consume it; choose an owning location without reducing it to local transaction handling |
| [VP diagrams](../../common-workflow/architecture/design/vp-diagrams.skill.md) | Current authoring/extension skills consume it; reconcile its text-tree requirement with the updated mermaid-diagram treeView-beta requirement before moving |
| [Legacy Integration/Client split](../../common-workflow/architecture/core/solution-integration-client-layering.skill/solution-integration-client-layering.skill.md) | Adapt old Integration→current Client and old Client→current Service responsibilities; coordinate the narrower client-retirement task |
| [Go cached DB](../../go/architecture/solutions/solution-cached-db.skill/solution-cached-db.skill.md) and [TaskBox example](../../go/architecture/plateau/gw009-001) | Redis-backed cache and TaskBox transaction/fencing behavior need their own current contracts/evidence; a planned row does not replace them |
| [.NET external-created entity](../../dotnet/architecture/solutions/solution-external-created-entity.skill/solution-external-created-entity.skill.md) vs [current external ID](../spec/vp-external-id.skill/vp-external-id.skill.md) | Additional unique Guid and caller UUIDv7 primary key are different contracts; current stack delivery is also absent |
| [.NET solution family](../../dotnet/architecture/feature/feature-model.md) | Compare SoftValueObjects, shared rules, validation/exception pipelines, Cecil checks and complete plateau guarantees before claiming replacement |
| [Angular family models](../../angular/architecture) and [Ansible role contract](../../ansible/architecture/role/solution/solution-ansible-role-var.skill/solution-ansible-role-var.skill.md) | Decide future family/contract ownership separately; do not force them into Service or register a second kind during retirement |
| [Python packaging](../../python/architecture/solutions/solution-cli-packaging.skill/solution-cli-packaging.skill.md) and [current consumer ADR](../python/vp-http-api-in-python.skill/adr/contract-read-from-the-project-tree.md) | Preserve metadata/backend/package-data guarantees and owning ADR links; current pyproject examples already provide some packaging mechanisms, so assess the exact remaining gap |

## Migration order

| Batch | Scope and acceptance | Start condition |
|---|---|---|
| 1 | Shared design procedures/reference bundles: propose authoring destinations with stable names; repair links, generator inputs and selections, validate shared semantics and sync | Agree compatibility for published old subpaths; resolve the diagram-rule conflict and consistency-contract owner |
| 2 | Go/.NET/Python guarantee matrix: compare complete old scenarios with current spec and stack delivery, including intentionally changed identity and CLI behavior | Batch 1 source ownership settled; missing contracts remain explicit planned work |
| 3 | Fill or retain uncovered guarantees; migrate real consumers and representative compositions; run affected example/template/conformance/runtime checks | A replacement is implemented and verified, or an explicit retention decision exists |
| 4 | Retire only proven redundant sources; preserve history and references, repair selections and regenerate indexes | No unresolved required consumer, completed compatibility policy and replacement evidence for each removal |

Coordinate [legacy clients](service/backlog/legacy-client-skills.md), [development guidance](service/backlog/develop-guidance-migration.md), [legacy .NET test placement](service/backlog/legacy-dotnet-test-location.md) and [Go routes](service/backlog/go-api-route-guidance.md) through their existing cards. This plan does not duplicate those tasks or trigger the second-kind implementation move. [ADR status normalization](service/backlog/normalize-adr-status.md) remains deferred until the actual transition finishes.

## Consumer evidence and limits

The scanner resolves tracked Markdown/wiki links and imports, records source/config/template path references and bare-name mentions, and expands directory sync selections. Each reference retains its source role: skill contract, active ADR, example/template, sync selection, source/documentation, or history/audit tooling. A mention in a validation log is not a runtime dependency. Multiple recognized syntaxes on one target/source/line are one reference record.

The root ai-skills.yaml selects the published master version of common-workflow architecture/design; test/ai-skills.yaml selects local stack/common roots. Those are different consumers. The audit finds selection paths but does not fetch remote master content or enumerate other repositories' selections. Generated copies and this audit's own derived files are excluded as independent consumers; absence of tracked consumers does not prove absence of published users.

## Verification

Run `python3 library/architecture/agent/design-rethink/wave-5/audit.py` from the repository root to verify inventory freshness, full asset ownership/classification and candidate/reference validity. After source changes, regenerate with `--write` and review the classification/consumer diff. Use `--unit <skill-path>` to inspect one expanded disposition, or `--consumers <legacy-file-or-directory>` to list its consumer records without decoding the compact path-indexed JSON manually. The snapshot declares its schema/column order and interns repeated paths; numeric indexes are serialization details, not new feature or VP identities. The scanner performs no migration or deletion. The [stage record](../agent/design-rethink/wave-5/STATUS.md) preserves scope and unresolved decisions; the [retirement card](service/backlog/legacy-architecture-retirement.md) remains the task owner.
