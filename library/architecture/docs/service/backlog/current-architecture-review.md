# Review the remaining current-catalog scope

Status: Needs decision

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: after PR #323 the agent moved to legacy retirement too early. The owner clarified that the current library/architecture must be completed first. The existing queue mixed current defects, design proposals, conditional future work and old-catalog cleanup without an explicit completion boundary.

## Sources and scope

- [Current catalog](../../../README.md)
- [Authoring procedures and documentation contract](../../../authoring/README.md)
- [Service feature map](../feature-map.md)
- [Service VP map](../vp-map.md)
- [Base/layer ownership](../base-capabilities.md)
- [Per-language layouts](../layouts)
- [Original redesign invariants](../../../agent/design-rethink/INVARIANTS.md)
- [Final acceptance task](current-architecture-acceptance.md)

Review authoring, documentation, normative spec and Go/.NET/Python realizations against the owner's accepted requirements. Required layer contracts outside architecture are inputs. Do not migrate or clean old catalogs during this task; a current contract's dependency on old guidance is a gap to classify, not permission for wholesale retirement. Any necessary repair to that shared input must have an explicit current-phase scope; defer unrelated relocation or cleanup.

## Dependencies and start condition

Start next. PR #319 accepted the documentation shape, PR #323 delivered authoring skills and PR #325 completed wrapping cleanup; none independently proves that the complete rework is finished.

## Expected result

Produce a concise requirement-to-artifact/evidence matrix: delivered and verified; required repair or missing delivery; unresolved decision; explicitly future/deferred. Check the client/service contract and layer links, both maps and dependencies/status, aggregate layouts, authoring procedure outputs and current spec/stack consistency. Check the updated Mermaid requirements where the current architecture consumes diagram guidance.

Present the remaining completion scope to the owner, including which attach/middleware work is required and which Client/Service reuse, library extraction or planned VP deliveries are future work. Do not presume that every planned VP must be implemented, or that all planned VPs are outside scope. Create/update specific task cards for admitted gaps, order their real dependencies and keep the legacy phase gated until final acceptance.

## Validation

Every original requirement has an explicit disposition and source/check evidence; every required gap has one owning task. Review the matrix against actual skills/examples and run appropriate existing checks without treating file presence as readiness. Preserve declared feature semantics and planned states. Verify that unfinished or deliberately deferred work cannot be mistaken for catalog acceptance.

## Open decisions

The owner must confirm the remaining delivery boundary and disposition of proposals. The governing sequence is already decided: complete and accept the current architecture, then begin legacy cleanup. This review does not reopen settled layer/client responsibilities or admit a new kind.

## Review result

The [requirement/evidence matrix](../current-architecture-review.md) and [scope check](../../../agent/design-rethink/wave-6/check.py) are prepared. Confirmed diagram, placement-proof and task-context gaps have new owners; existing error/health tasks remain required. Accepted Go notification work now has a task, while its release scope and the attach/middleware proposal dispositions need owner review. No current readiness or legacy source was changed.
