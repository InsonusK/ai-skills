# Move Service implementations to per-kind roots

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner originally deferred the agreed Service-root migration until admission of a second kind. During PR #332 review, the owner requested executing the existing second-kind-transition procedure now as part of finishing the current catalog. This explicit scope change replaces the former trigger; it does not invent or register another kind. This existing card is reused instead of creating a duplicate migration task.

## Sources and scope

- Historical transition procedure: retired after this migration; its agreed move/repair/verify steps are preserved in this card.
- [Permanent per-kind layout decision](../../../authoring/architecture-kind-create.skill/adr/kind-admission-and-layout.md)
- [Kind admission skill](../../../authoring/architecture-kind-create.skill/architecture-kind-create.skill.md)
- [Kind registry](../../kinds.json)
- [Current catalog](../../../README.md)
- [Current specs](../../../implementation/service/spec)
- [Current Go realizations](../../../implementation/service/go)
- [Following test/report separation](architecture-test-separation.md)

Move spec/ to implementation/service/spec/ and every existing stack root to implementation/service/{stack}/ under library/architecture. Inventory all affected consumers before moving. Preserve behavior, identifiers, delivery status and the Service-only registry. Do not start legacy retirement or add a new repository kind.

## Dependencies and start condition

The owner explicitly authorized this migration within wp-refactoring now, overriding the old second-kind trigger. Use the reviewed catalog baseline. Complete this migration before relocating validation tooling/reports so the latter task can use the final implementation paths.

## Expected result

Execute the relevant migration steps from the transition procedure: repair relative/root links, registry paths, sync selections, manifests, attach/conformance/template bindings, scripts, examples and layout documentation. Steps registering a new kind are inapplicable because this task only migrates Service. Future kinds will use implementation/{kind}/spec/ and implementation/{kind}/{stack}/.

After verification, retire the temporary transition reference and all active instructions mentioning that one-time move from the maintained authoring source, including its checklist, Core Principle, README and worked example. Amend the active admission ADR to retain the permanent per-kind-root decision. Preserve the migration history in this card; do not erase its original rationale. Update consumers and checks to the permanent layout rather than leaving compatibility instructions that require another Service move.

## Validation

Require no unresolved active references to old Service implementation roots, valid registry/navigation and sync selections, preserved template/conformance/attach contracts, and passing affected runtime and repository checks. Historical descriptions may retain old paths only when clearly historical. Verify subsequent kind admission uses per-kind roots without repeating the Service migration and does not rely on the retired temporary reference.

## Open decisions

Destination roots and execution timing are agreed by the owner. No second-kind scope is implied. This is a bounded migration with settled architecture, so effort is low; any newly discovered architectural fork must be recorded before changing the contract.

## Outcome

Service spec and Go/.NET/Python roots migrated to implementation/service; registry remains Service-only, consumers repaired and temporary transition retired. Structural, sync and baseline runtime checks pass; Owner merged PR #334 with stage PR #335.
