# Audit and retire the old architecture catalogs

Status: Needs decision

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner expects the old common-workflow and per-stack architecture sections to become obsolete after the new architecture catalog is organized. Their contents must be classified and consumers migrated before deprecation or deletion.

## Sources and scope

- [Old common architecture](../../../../common-workflow/architecture)
- [Old Go architecture](../../../../go/architecture)
- [Old .NET architecture](../../../../dotnet/architecture)
- [Old Python architecture](../../../../python/architecture)
- [Focused client retirement](legacy-client-skills.md)
- [Complete audit and migration plan](../../legacy-architecture.md)
- [Reproducible inventory and stage evidence](../../../agent/design-rethink/wave-5/STATUS.md)

## Dependencies and start condition

Begin full migration after the new documentation and authoring contracts are ready; a read-only inventory can start earlier. Required consumers without replacements block removal.

## Expected result

Inventory library/common-workflow/architecture and every library/{stack}/architecture, including additional stacks actually present. Classify each item as retained reference, reusable procedure to migrate, superseded implementation to replace, or history to preserve. Record destination, replacement, consumer set and readiness. Reuse the established Service feature model. Update links, selections and sync inputs; deprecate/remove only after replacement and migration checks. Do not mark the whole old tree obsolete automatically.

## Validation

Search tracked links/config/templates and consumer selections, validate all replacements and sync, and execute tests for changed runnable deliveries. The inventory must account for every old item and unresolved consumer.

## Open decisions

The inventory now identifies concrete decisions: compatibility for externally selected published subpaths; retained ownership versus future kind admission for Angular/Ansible; the normative home of cross-system consistency guidance; and treatment of deliberately different identity/CLI contracts. The proposed sequence is shared-procedure relocation before verified delivery migration, with no blanket deletion. Coordinate the narrower client and test-location retirement tasks rather than duplicating them.

## Audit result and remaining work

PR #323 completed the documentation/authoring prerequisite. The fifth stage inventories all six actual old roots: 3234 tracked assets and 673 skills, including Angular and Ansible. Each asset has an owner/disposition and tracked consumers; candidate replacements are explicitly unverified. Active references from the current catalog to old reference, consistency, diagram and Python packaging contracts block blanket deletion.

The audit stage is complete for review; the retirement task is not complete. Next resolve published-path compatibility and the owning location of shared contracts, then migrate procedures/consumers and prove replacement guarantees per delivery. Angular/Ansible family ownership and non-equivalent .NET identity/Python CLI contracts require explicit treatment; no new kind is admitted here. External consumer absence is not established by local search. Keep ADR-status normalization deferred until the actual transition finishes.
