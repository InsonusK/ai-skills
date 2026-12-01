# Accept the completed architecture catalog refactoring

Status: Deferred

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner required the current architecture update to finish before old-skill cleanup. Merged subtask PRs were previously mistaken for that final completion. This task owns the wp-refactoring acceptance boundary; its completion makes the current rethink-architecture-design result ready for the owner to merge into develop.

## Sources and scope

- [Remaining-scope review](current-architecture-review.md)
- [Requirement/evidence matrix](../current-architecture-review.md)
- [Current catalog](../../../README.md)
- [Authoring contract](../../../authoring/README.md)
- [Service documentation](../README.md)
- [Current design gates](../../../agent/design-rethink/check.py)
- [Service implementation-root migration](second-kind-layout.md)
- [Catalog test/report separation](architecture-test-separation.md)
- [Legacy transition task](legacy-architecture-retirement.md)

Validate wp-refactoring end to end across the agreed authoring/docs/spec/stack organization and existing contracts. This task does not perform legacy cleanup, add a second kind or silently expand scope to every planned VP.

## Dependencies and start condition

Start when all other required wp-refactoring tasks are complete and verified according to workpackages.json. Runtime error/health repairs, attach/middleware evolution and Go notifications have separate package owners and do not block this refactoring merge. A regression introduced by the refactoring remains a refactoring blocker and must not be hidden in another package.

## Expected result

Reconcile the requirement/evidence matrix with the final catalog. Confirm Service implementations use implementation/service roots and catalog tests/reports are separated from explanatory docs. Confirm that both maps, dependency views, readiness, layer contracts, spec/stack examples and aggregate layouts agree; require appropriate checks for changed runtime deliveries. Keep planned capabilities and known defects explicit under their own workpackages; task assignment and package membership do not claim those defects are fixed.

Give the owner the concrete completion report and reviewable changes. Record the owner's acceptance of this workpackage before marking this card Completed and presenting its package PR into develop. Legacy work starts only after that merge, in its own package branch. Passing automated checks or merging a different subtask does not stand in for that acceptance.

## Validation

Run the relevant design, link/sync, backlog, diagram and changed-runtime checks. Inspect remaining gaps and open decisions against their agreed dispositions. Completion evidence must identify the accepted scope and owner acceptance; verify that no refactoring regression or unfinished package obligation is hidden in another workpackage and no legacy source was removed as part of acceptance.

## Open decisions

The owner accepts the final reviewed result; required implementation decisions must already be settled by their owning tasks. Any newly found refactoring gap remains in wp-refactoring; independently owned behavior changes keep their own completion criteria.
