# Audit and retire the old architecture catalogs

Status: Needs decision

Workpackage: [wp-legacy-migration](README.md#wp-legacy-migration)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner expects the old common-workflow and per-stack architecture sections to become obsolete after the new architecture catalog is organized. Their contents must be classified and consumers migrated before deprecation or deletion.

## Sources and scope

- [Old common architecture](../../../../common-workflow/architecture)
- [Old Go architecture](../../../../go/architecture)
- [Old .NET architecture](../../../../dotnet/architecture)
- [Old Python architecture](../../../../python/architecture)
- [Focused client retirement](legacy-client-skills.md)

## Dependencies and start condition

Start only after [wp-refactoring](README.md#wp-refactoring) is accepted and merged into develop; respect this gate for inventory, compatibility investigation and migration as well as deletion.

After current-catalog acceptance, agree the retained contracts and replacement plan before migration. Required consumers without replacements block removal. The prepared audit in PR #326 is paused context, not a completed retirement or permission to resume before this gate. Resume or recreate that audit on the legacy package branch from develop; do not merge it into the refactoring branch.

## Expected result

Inventory library/common-workflow/architecture and every library/{stack}/architecture, including additional stacks actually present. Classify each item as retained reference, reusable procedure to migrate, superseded implementation to replace, or history to preserve. Record destination, replacement, consumer set and readiness. Reuse the established Service feature model. Update links, selections and sync inputs; deprecate/remove only after replacement and migration checks. Do not mark the whole old tree obsolete automatically.

## Validation

Search tracked links/config/templates and consumer selections, validate all replacements and sync, and execute tests for changed runnable deliveries. The inventory must account for every old item and unresolved consumer.

## Open decisions

Exact destinations and retirement timing depend on the inventory. Common foundational guidance may survive under a new owner. Coordinate the narrower client and test-location retirement tasks rather than duplicating them.

## Resumed audit — stage 1

The start gate is satisfied on develop. The [migration anchor](../../legacy-architecture.md) refreshes closed PR #326 on the independent wp-legacy-migration package branch and includes all six architecture roots plus the coordinated development-source inventory. The [stage record and manifest](../../../test/legacy-migration/STATUS.md) identify evidence and remaining decisions. No old source has been moved or removed; the package and this task remain open. Owner review of retained scope, destinations and published-path compatibility precedes dependent implementation stages.

## Authoring review before migration

Owner review on 2026-12-03 requires an explicit merge/rewrite/remove/retain decision for every old design procedure before authoring migration. The old Solution and Plateau creation procedures are obsolete for current Service authoring; live consumers and owned reference/history assets require separate treatment, not automatic preservation of the old pipeline. Stage 2a of the migration anchor owns the proposed comparison; no blanket move into architecture/authoring is authorized.

## Stage 2a result for review

The owner merged the execution anchor in PR #355, including #356/#357. The [authoring decision record](../../../test/legacy-migration/authoring/REVIEW.md) covers all 12 old design entry points, 145 named clauses, all 122 owned files and their tracked consumers. It proposes exact merge/rewrite/remove/retain outcomes, an explicit foundation-authoring owner, stable reference holds and a legacy-maintenance/current-selection boundary. It changes no old source or runtime delivery. Stage 2b waits for owner acceptance and merge of this decision artifact; physical removals still require the per-source consumer/asset and published-path gates.
