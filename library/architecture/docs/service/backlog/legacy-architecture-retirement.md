# Audit and retire the old architecture catalogs

Status: Deferred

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

Begin full migration after the new documentation and authoring contracts are ready; a read-only inventory can start earlier. Required consumers without replacements block removal.

## Expected result

Inventory library/common-workflow/architecture and every library/{stack}/architecture, including additional stacks actually present. Classify each item as retained reference, reusable procedure to migrate, superseded implementation to replace, or history to preserve. Record destination, replacement, consumer set and readiness. Reuse the established Service feature model. Update links, selections and sync inputs; deprecate/remove only after replacement and migration checks. Do not mark the whole old tree obsolete automatically.

## Validation

Search tracked links/config/templates and consumer selections, validate all replacements and sync, and execute tests for changed runnable deliveries. The inventory must account for every old item and unresolved consumer.

## Open decisions

Exact destinations and retirement timing depend on the inventory. Common foundational guidance may survive under a new owner. Coordinate the narrower client and test-location retirement tasks rather than duplicating them.
