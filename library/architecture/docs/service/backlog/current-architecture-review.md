# Review the remaining current-catalog scope

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: after PR #323 the agent moved to legacy retirement too early. The owner clarified that the current library/architecture must be completed first. The queue mixed refactoring obligations, pre-existing defects, capability evolution and old-catalog cleanup. The owner subsequently required bounded workpackages, each releasable to develop when complete.

## Sources and scope

- [Current catalog](../../../README.md)
- [Authoring procedures and documentation contract](../../../authoring/README.md)
- [Service feature map](../feature-map.md)
- [Service VP map](../vp-map.md)
- [Base/layer ownership](../base-capabilities.md)
- [Per-language layouts](../layouts)
- [Original redesign invariants](../../../test/design-rethink/INVARIANTS.md)
- [Final acceptance task](current-architecture-acceptance.md)

Review authoring, documentation, normative spec and Go/.NET/Python realizations against the owner's accepted requirements. Required layer contracts outside architecture are inputs. Do not migrate or clean old catalogs during this task; a current contract's dependency on old guidance is a gap to classify, not permission for wholesale retirement. Any necessary repair to that shared input must have an explicit current-phase scope; defer unrelated relocation or cleanup.

## Dependencies and start condition

Start next. PR #319 accepted the documentation shape, PR #323 delivered authoring skills and PR #325 completed wrapping cleanup; none independently proves that the complete rework is finished.

## Expected result

Produce a concise requirement-to-artifact/evidence matrix: delivered and verified; required repair or missing delivery; unresolved decision; explicitly future/deferred. Check the client/service contract and layer links, both maps and dependencies/status, aggregate layouts, authoring procedure outputs and current spec/stack consistency. Check the updated Mermaid requirements where the current architecture consumes diagram guidance.

Present the remaining completion scope to the owner, using the explicit workpackage membership: refactoring scope versus separately releasable corrective, evolution and legacy results. Do not presume that every planned VP must be implemented, or that all planned VPs are outside scope. Create/update task cards and one bounded package owner for admitted gaps; order actual dependencies and keep legacy migration gated until the refactoring package merges.

## Validation

Every original requirement has an explicit disposition and source/check evidence; every required gap has one owning task. Review the matrix against actual skills/examples and run appropriate existing checks without treating file presence as readiness. Preserve declared feature semantics and planned states. Verify that unfinished or deliberately deferred work cannot be mistaken for catalog acceptance.

## Open decisions

The owner accepted the review and workpackage boundaries by merging PR #328 and its workpackage correction #329; unrelated proposal decisions belong to their own workpackages. The governing sequence is already decided: complete and accept the current architecture, then begin legacy cleanup. This review does not reopen settled layer/client responsibilities or admit a new kind.

## Review result

The [requirement/evidence matrix](../../../test/reports/service/current-architecture-review.md) and [scope check](../../../test/design-rethink/wave-6/check.py) are prepared. Diagram, placement-proof and task-context gaps belong to wp-refactoring. Error/health corrections, accepted Go notification delivery and attach/middleware proposal decisions have separate workpackage owners and no longer hold refactoring acceptance open. No current readiness or legacy source was changed.

## Outcome

The owner merged the requirement review (#328), workpackage correction (#329) and effort calibration (#330). The remaining refactoring boundary is recorded, with runtime evolution and legacy migration separately owned. This closes the scope-review task, not final workpackage acceptance; diagram conversion, planned-task context and final acceptance retain their own statuses.
