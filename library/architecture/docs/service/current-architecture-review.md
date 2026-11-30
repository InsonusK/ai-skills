# Current architecture: remaining completion scope

This review compares the owner's original rework requirements with the current authoring, documentation, spec and Go/.NET/Python deliveries. The backlog is now divided into bounded workpackages. The current wp-refactoring still needs its documentary/verification work, while known runtime corrections, capability evolution and legacy migration have their own releasable results. This review records facts and package ownership, not implementation-readiness promotion.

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
| Mechanical prevention of incompatible VP placement | [Placement gate and evidence](layout-placement.md) now check actual paths, explicit fixed aliases, application contributors and original edit ownership | [Placement verification](backlog/layout-ownership-validation.md) delivered; runtime ordering and automatic application-code integration remain separate |
| Reusable kind, feature-map, VP-map and VP creation procedures | [Authoring entry](../../authoring/README.md) and [independent applications](../../agent/design-rethink/wave-4/REVIEW.md) cover four procedures and one shared documentation contract | Delivered procedures; their diagram input needs the narrow conformance repair |
| Correct classification of data rejected during reconstruction | Go wraps stored domain validation with its original kind; Python directly reconstructs invalid rows and preserves domain-invalid classification | [Invalid loaded data](backlog/invalid-loaded-entity.md); .NET requires targeted confirmation |
| Deployment verification matching management readiness port | Four deployment guide templates still curl the API host-port, while probe templates use health-port | [Health port](backlog/deployment-health-port.md) |
| Accepted Go in-process notifications joining command UoW | The accepted pending decision is preserved in [VP open questions](vp-map.md#open-questions), but Go notification dispatch is absent | [Go notifications](backlog/go-notification-uow.md); current command UoW remains delivered |
| Attach/shared-edit and construction-time middleware selection | [Attach investigation](../../agent/attach-rule/REVIEW.md) and [middleware card](backlog/middleware-selection.md) are proposals, not approved redesigns | Decide adoption or explicit deferral in their owning cards |

The [machine requirement record](../../agent/design-rethink/wave-6/review.json) binds each reviewed area to sources and one task where action is needed. It checks traceability, not behavioral equivalence or acceptance.

## Required results of the refactoring workpackage

1. Reconcile the published Mermaid source, the consumed VP directory-diagram rule and current consumers with the owner-supplied treeView-beta/config contract, preserving path semantics. This includes only the shared input needed by the current catalog, not relocation of the old pipeline.
2. **Completed:** [aggregate placement/ownership validation](layout-placement.md) now covers concrete source paths, explicit shared files and alternative fixture modes; its limitations are recorded with the evidence.
3. Give planned/spec-only delivery and unmapped Common/test/cache work recoverable task ownership and an explicit release-scope disposition.
Corrupt loaded-data classification is owned by wp-loaded-data-errors; Go/Python paths are confirmed and .NET needs targeted verification. Deployment readiness guides are owned by wp-health-verification. Both remain real defects, but their correction is a separate package, not a condition for finishing catalog refactoring.

The Mermaid requirement comes from the owner-updated installed skill dated 20261128; this branch's published source still has the older 20261011 contract. The low-effort diagram task, reserved by the owner for another model, repairs that source/input mismatch as well as current consumers; the source link is not evidence that the updated rule was already published.

The three refactoring obligations are in [wp-refactoring](backlog/README.md#wp-refactoring); the queue separately identifies the corrective workpackages. No runtime source or implementation contract is repaired by this review itself.

## Decisions that must remain explicit

- **Go notifications:** accepted behavior is owned by wp-go-notifications after the refactoring baseline merges. Schedule and design that package without silently dropping the requirement or relabeling it as a newly proposed VP.
- **Attach and middleware:** their proposal decisions and adopted implementation belong to wp-composition. The existing active contract can remain during wp-refactoring; no mandatory stage methods, attributes or factory are inferred here.
- **Planned deliveries and Common coverage:** the model has 12 planned choices plus spec-only external-ID stack work; TestConformance and cache-storage coverage remain unmapped. The original rework requested their planning/documentation, but current-release implementation scope is not established by a row or folder. Create bounded delivery packages/cards as part of planning; their runtime implementation does not become a refactoring obligation. Each delivery package still needs its own scope and evidence.

The current source contains 14 spec contracts and 13 stack realizations per language. That count establishes coverage of existing artifacts only. It does not certify the full feature family or fill its planned gaps. Historical wave-2 runtime evidence is referenced as historical evidence; no runtime suite was rerun for this read-only review.

## Recommended next sequence

Complete wp-refactoring: directory diagrams (low effort, reserved by the owner for another model), promised placement verification, contextual future-package planning and package acceptance. When that result passes its checks, give the owner the refactoring PR into develop; do not wait for unrelated corrective or evolution packages.

Then select a separate bounded package from [the registry](backlog/workpackages.json). Legacy migration requires the merged refactoring baseline, not completion of notifications, middleware redesign, reuse or package extraction. Use package-specific branches and stage/review PRs; the owner merges each completed package into develop. Known defects remain visible in their own packages, and any regression introduced by refactoring remains a blocker of that package itself. No new kind or readiness promotion is authorized by this review.
