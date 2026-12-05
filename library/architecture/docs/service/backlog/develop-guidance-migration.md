# Move common development guidance to develop catalogs

Status: Needs decision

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

1. Produce a source-to-destination map, including files merged into existing guidance, retained for legacy consumers or removed with approval.
2. Agree ambiguous ownership and compatibility before deleting source paths.
3. Move approved sources and repair all links, imports, templates and YAML subpaths/selections. Retain no competing source of truth.
4. Update documentation and resolve this card only after every source entry has an explicit disposition.

## Validation

Check every mapped destination exists and every removal has no unresolved consumer. Search tracked files for old paths, classify historical references, and run link-direction, skill sync and relevant skill-format checks. Build/test examples if their consumed instructions, templates or code change.

## Open decisions

The mapping for overlapping guidance and policy for external users of old paths require owner agreement. Simple file location does not authorize deleting or merging a contract.

## Logging direction — reviewed inputs and decisions

The [application-logging comparison](../../../test/legacy-migration/reviews/logging.md) covers the related implementations and shared policy across all three stacks. Most responsibilities are already reworked into the current base and payload-logging owner. Do not copy catch-based Critical severity, global/module logger recipes, or unconditional logging of every function into the current development catalog.

Preserve the [named log-event registry and its governance](../../../test/legacy-migration/reviews/logging.md#registry-contract-to-carry-forward): symbolic declarations/call-site references, unique stable IDs, no renumbering/reuse, and existing published ID/name/range meaning. The current ability to serialize an event_id value does not deliver that registry. Propose the shared requirement in the existing base contract with Go/.NET/Python realizations; retain useful old registry source/provenance until the governed counterpart is delivered or rehomed. These are log-event identities, including lifecycle and failure events, separately from business/public error codes and error kinds.

Standard .NET category filters and explicit attribute encoding work. A runtime-configurable category map and automatic native EventId bridge are separate optional follow-ups; neither substitutes for the registry. A new payload VP or restoration of the old host/provider is not justified by this evidence. Mark/omit sensitive fields with the existing payload mechanism rather than assume automatic classification of all personal data.

Owner review of those dispositions precedes policy migration/removal. Inspect and repair shared-policy consumers and provenance before deleting its entry path; the Python CLI's other responsibilities need their own direction review. This card now needs decisions for the scoped logging work, and remains open for all other development sources. It does not silently schedule a new runtime logging release.
