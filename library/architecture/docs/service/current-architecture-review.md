# Current architecture: remaining completion scope

This review compares the owner's original rework requirements with the current authoring, documentation, spec and Go/.NET/Python deliveries. The main deliverables exist, but the catalog is not ready for final acceptance: confirmed repairs, missing verification and release-scope decisions remain. This is a proposed completion scope for owner review, not an implementation-readiness authority.

## Requirement and evidence matrix

| Requirement | Evidence / verdict | Remaining owner |
|---|---|---|
| Discover declared repository kinds | [Registry](../kinds.json) and [index](../README.md) declare Service only; CLI is an interface, not another kind | Delivered documentation |
| Feature meaning, hierarchy/dependencies, VP and language coverage | [Feature-map](feature-map.md) preserves the reviewed model and explicit partial/unmapped coverage | Delivered documentation; missing delivery context is addressed below |
| Planned/current VPs, covered features, applicability and separate spec/stack status | [VP-map](vp-map.md) and [dependency detail](vp-dependencies.md) retain conditions, any-of groups and separate example ancestry | Delivered documentation; a planned status is not an implemented capability |
| Architecture decision ownership and history | [Decision index](decisions.md) links active owners and replacements | Delivered navigation; metadata normalization remains a post-transition task |
| Contextual, ordered task backlog | [Queue](backlog/README.md#queue) has goals/effort/phases, but planned delivery questions lack focused task ownership | [Delivery task context](backlog/planned-vp-task-context.md) |
| Logical layers, API client/service split and .NET physical projects | [Base owners](base-capabilities.md), shared develop contracts and [wave-2 evidence](../../agent/design-rethink/wave-2/STATUS.md) agree | Delivered rework; cross-module reuse/config is a conditional follow-up |
| Full per-language layout and base-capability view | [Go](layouts/go.md), [.NET](layouts/dotnet.md), [Python](layouts/python.md) cover the current specs and planned placements | Presentation needs [Mermaid conformance](backlog/architecture-diagram-conformance.md) |
| Mechanical prevention of incompatible VP placement | Existing wave-2 gate checks links and selected Client/Service parity, not aggregate ownership/path collision semantics | [Placement verification](backlog/layout-ownership-validation.md); no actual runtime collision is asserted by this audit |
| Reusable kind, feature-map, VP-map and VP creation procedures | [Authoring entry](../../authoring/README.md) and [independent applications](../../agent/design-rethink/wave-4/REVIEW.md) cover four procedures and one shared documentation contract | Delivered procedures; their diagram input needs the narrow conformance repair |
| Correct classification of data rejected during reconstruction | Go wraps stored domain validation with its original kind; Python directly reconstructs invalid rows and preserves domain-invalid classification | [Invalid loaded data](backlog/invalid-loaded-entity.md); .NET requires targeted confirmation |
| Deployment verification matching management readiness port | Four deployment guide templates still curl the API host-port, while probe templates use health-port | [Health port](backlog/deployment-health-port.md) |
| Accepted Go in-process notifications joining command UoW | The accepted pending decision is preserved in [VP open questions](vp-map.md#open-questions), but Go notification dispatch is absent | [Go notifications](backlog/go-notification-uow.md); current command UoW remains delivered |
| Attach/shared-edit and construction-time middleware selection | [Attach investigation](../../agent/attach-rule/REVIEW.md) and [middleware card](backlog/middleware-selection.md) are proposals, not approved redesigns | Decide adoption or explicit deferral in their owning cards |

The [machine requirement record](../../agent/design-rethink/wave-6/review.json) binds each reviewed area to sources and one task where action is needed. It checks traceability, not behavioral equivalence or acceptance.

## Confirmed repairs before acceptance

1. Reconcile the published Mermaid source, the consumed VP directory-diagram rule and current consumers with the owner-supplied treeView-beta/config contract, preserving path semantics. This includes only the shared input needed by the current catalog, not relocation of the old pipeline.
2. Deliver the promised aggregate placement/ownership validation, including legal shared files and alternatives; link presence is insufficient evidence of conflict prevention.
3. Give planned/spec-only delivery and unmapped Common/test/cache work recoverable task ownership and an explicit release-scope disposition.
4. Repair corrupt stored/upstream data classification where confirmed. Go and Python paths are identified; do not assume the same .NET failure without evidence.
5. Repair separate-port readiness verification in deployment guide inputs consumed by the current health capability.

The Mermaid requirement comes from the owner-updated installed skill dated 20261128; this branch's published source still has the older 20261011 contract. The narrow diagram task repairs that source/input mismatch as well as current consumers; the source link is not evidence that the updated rule was already published.

These tasks are now in the current phase of the [queue](backlog/README.md#queue). No runtime source or implementation contract is repaired by this review itself.

## Decisions that must remain explicit

- **Go notifications:** its behavior was accepted earlier; decide whether the missing delivery is part of current completion or explicitly scheduled later. Do not silently drop or relabel it as a newly proposed VP.
- **Attach and middleware:** review their existing concrete investigations; keeping the current interim composition or deferring the new selection mechanism is valid if explicitly accepted. No mandatory stage methods, attributes or behavior factory are inferred here.
- **Planned deliveries and Common coverage:** the model has 12 planned choices plus spec-only external-ID stack work; TestConformance and cache-storage coverage remain unmapped. The original rework requested their planning/documentation, but current-release implementation scope is not established by a row or folder. Ask which deliveries must finish now and create their concrete cards before acceptance; neither implement-all nor defer-all is assumed.

The current source contains 14 spec contracts and 13 stack realizations per language. That count establishes coverage of existing artifacts only. It does not certify the full feature family or fill its planned gaps. Historical wave-2 runtime evidence is referenced as historical evidence; no runtime suite was rerun for this read-only review.

## Recommended next sequence

Accept or amend this completion scope, then handle diagram/placement/documentation repairs and the already confirmed error/health defects. Resolve attach/middleware and Go notification release scope explicitly; use those decisions before changes that depend on their registration contract. Convert any newly included delivery into current-phase tasks. Run the appropriate checks and [final acceptance](backlog/current-architecture-acceptance.md) against the actual agreed scope.

Legacy inventory/retirement, common develop migration and broad old-catalog cleanup remain deferred until that acceptance. Cross-module reuse/provider config, package extraction and the second-kind move retain their independent triggers unless the owner explicitly brings a concrete part into current scope. No new kind, readiness promotion or blanket removal is authorized by this review.
