# Retire legacy client guidance with the old catalogs

Status: Deferred

Workpackage: [wp-legacy-migration](README.md#wp-legacy-migration)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md)

## Context

New architecture clients follow the shared api-client contract: an API-specific configuration group, timeout and an in-process emulator for tests. The owner discontinued old Go/.NET/Python catalogs. Their client consumers are removed with those trees; only surviving current or supported-family consumers need guidance repair before obsolete shared files retire.

## Sources and scope

- [New client contract](../../../../develop/core/api-client.skill/api-client.skill.md)
- [Legacy client development guidance](../../../../common-workflow/develop/api-client-develop.skill.md)
- [Legacy mocking guidance](../../../../common-workflow/develop/client-mocking.skill.md)
- [Current Go clients](../../../implementation/service/go)
- [Current .NET clients](../../../implementation/service/dotnet)
- [Current Python clients](../../../implementation/service/python)

Retire the two named legacy skills after surviving current/supported consumers have valid guidance; delete unsupported backend consumers with their trees. Do not replace the new client contract or broaden the task to unrelated common-workflow skills.

## Dependencies and start condition

Start only after [wp-refactoring](README.md#wp-refactoring) is accepted and merged into develop; respect this gate for inventory, compatibility investigation and migration as well as deletion.

Backend retirement is owner-authorized; no maintenance window or equivalent implementation is required for discontinued consumers. First inventory every reference, including source imports, YAML skill selections and template text. Coordinate with [develop migration](develop-guidance-migration.md).

## Expected result

1. Classify each consumer as surviving current/supported or retiring backend; repair only the surviving inputs before deleting shared guidance.
2. Update surviving consumers to applicable current contracts; do not convert discontinued backend projects.
3. Remove old shared files after current/supported dependencies are handled; retiring backend references are not live-dependency blockers; repair all links and skill selections. Update the catalog status and this card.

## Validation

Search all tracked source/config/template files for both old skill names; classify every remaining hit as historical or repair it. Run sync and link checks. Run current HTTP/gRPC client examples in every supported stack whose behavior or templates change; preserve timeout settings and emulator-based testing.

## Open decisions

The owner authorized retirement of old Go/.NET/Python implementations. Only exact surviving shared-guidance dependencies and removal slices remain to be resolved; do not infer continued support from unknown external users of discontinued paths.
