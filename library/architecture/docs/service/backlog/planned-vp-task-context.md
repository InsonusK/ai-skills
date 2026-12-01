# Give planned deliveries and unmapped capabilities recoverable task context

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

The two maps retain planned VP questions and readiness, but the backlog has no focused delivery cards for 12 planned choices or the spec-only external-ID realization work. Common TestConformance and cache-storage gaps are also visible in the feature map without an owning delivery/scope plan.

## Sources and scope

- [Authoritative catalog model](../catalog.json)
- [VP choices and open questions](../vp-map.md)
- [Feature coverage gaps](../feature-map.md)
- [Backlog documentation contract](../../../authoring/architecture-documentation.skill/architecture-documentation.skill.md)

Create contextual task ownership for all currently planned/spec-only delivery intents and the admitted nonmapped capability gaps. Do not create a selectable VP for every grouping node, fabricate stable names for planned-* keys or implement all future capabilities in this documentation task.

## Dependencies and start condition

Can start independently within wp-refactoring; use current source evidence and retain unresolved semantics explicitly.

## Expected result

Create bounded future workpackages and focused task cards with origin, sources, actual prerequisite/OR/conditional semantics, requested spec/stack scope, effort, completion/merge criteria, checks and open decisions. Order selection work before dependent delivery without inventing a mandatory adapter or DB for every mode. Keep new capability delivery outside wp-refactoring unless it repairs a demonstrated regression or an explicit package scope change is agreed; planning and ownership documentation belongs to this package, implementation belongs to the selected delivery package. Link each delivery intent to one task owner while retaining a single readiness source.

## Validation

Check that each of the 12 planned VP records plus external-ID stack work has task ownership, and that Common/test/cache gaps have explicit dispositions. Verify card/index correspondence, dependencies/evidence, and no readiness promotion or discarded feature. New cards do not constitute implemented specs or approved unanswered contracts.

## Open decisions

Each future package's implementation scope remains an owner decision; capability planning was requested, but that does not establish that all future realizations must be implemented in this rework.

## Outcome

13 delivery intents have unique task owners; Common testing and cache-storage gaps have explicit dispositions in 12 bounded future packages. Readiness unchanged; Owner merged PR #334 with stage PR #335.
