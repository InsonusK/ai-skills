# Create the four architecture authoring skills

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner requested reusable procedures to create feature-map, VP-map and VP, then added architecture-kind-create. The procedures must express the agreed readable documents instead of reproducing a particular sample service literally.

## Sources and scope

- [Procedure entry points](../../../authoring/README.md)
- [Stage validation and independent audit](../../../agent/design-rethink/wave-4/REVIEW.md)
- [Shared documentation contract](../../../authoring/architecture-documentation.skill/architecture-documentation.skill.md)
- [Documentation task](catalog-documentation.md)
- [Skill standard](../../../../design/skill-design.skill/skill-design.skill.md)

## Dependencies and start condition

The owner accepted the documentation shape by merging PR #319 and authorized the authoring stage. Names are architecture-kind-create, architecture-feature-map-create, architecture-vp-map-create and architecture-vp-create.

## Expected result

Create exportable skills under authoring/ with clear triggers, inputs, owned outputs and checks, applying architecture-documentation as the shared output contract instead of duplicating its rules. Cover existing/planned features, typed groups/dependencies, bidirectional VP mapping, applicable languages, evidence-based readiness, task provenance/order and the backlog effort vocabulary (low/medium/high), layouts and update propagation. Keep application examples illustrative. Include the temporary second-kind transition in architecture-kind-create and its removal after successful migration.

## Validation

Check skill structure/content/tags, ADR registration, links/sync and a worked update of a representative feature/VP/kind without inventing a second real kind. Require an independent conformance audit.

## Open decisions

Directory and four procedure roles are agreed. A new kind needs its own justified family model; no agent-team kind is declared merely to exercise the procedure.

## Outcome

The owner accepted the four reusable procedures, their owning ADRs and worked applications by merging PR #323. The shared documentation contract remains their output owner. Structural/link/ADR/repository checks and independent forward applications pass; no real second kind or new runtime VP implementation was created. The temporary second-kind instruction remains active until its owning catalog completes the separate migration.
