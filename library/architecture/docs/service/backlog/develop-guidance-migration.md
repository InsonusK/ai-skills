# Move common development guidance to develop catalogs

Status: Deferred

Workpackage: [wp-legacy-migration](README.md#wp-legacy-migration)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md)

## Context

Some general development skills still live under common-workflow/develop, while newer guidance uses library/develop/core and stack directories. Moving files without classifying their semantics can preserve conflicting guidance or break skill selection and relative links.

## Sources and scope

- [Source inventory](../../../../common-workflow/develop)
- [Destination catalogs and existing contracts](../../../../develop)
- [Skill structure and link conventions](../../../../design/skill-design.skill/skill-design.skill.md)

Inventory every source skill and assign a destination, merge target or explicit retention reason. Classify stack-neutral versus stack-specific content. Do not move the whole directory mechanically or edit generated skill copies.

## Dependencies and start condition

Start only after [wp-refactoring](README.md#wp-refactoring) is accepted and merged into develop; respect this gate for inventory, compatibility investigation and migration as well as deletion.

Start when a develop-guidance migration pass is scheduled. Resolve [legacy client retirement](legacy-client-skills.md) and [Go API route guidance](go-api-route-guidance.md) per skill before moving them; these tasks need not wait for one giant migration.

## Expected result

1. Produce a source-to-destination map, including files merged into existing guidance, needed by surviving current/supported consumers or removed under the approved backend-retirement scope.
2. Agree ambiguous ownership and compatibility before deleting source paths.
3. Move approved sources and repair all links, imports, templates and YAML subpaths/selections. Retain no competing source of truth.
4. Update documentation and resolve this card only after every source entry has an explicit disposition.

## Validation

Check every mapped destination exists and every removal has no unresolved surviving current/supported consumer. References inside discontinued backend bundles disappear with their sources. Search tracked files for old paths, classify historical references, and run link-direction, skill sync and relevant skill-format checks. Build/test examples if their consumed instructions, templates or code change.

## Open decisions

Overlapping current guidance still needs explicit ownership. Old Go/.NET/Python implementation retirement is already owner-authorized and unknown external users do not create an implicit maintenance obligation. Simple file location does not authorize deleting or merging a contract.
