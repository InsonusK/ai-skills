# Outbox

Status: Deferred

Workpackage: [wp-outbox](README.md#wp-outbox)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the retained `planned-outbox` delivery intent in the catalog model and its evidence. The catalog records this choice as planned, with unresolved semantics retained below. This card owns delivery planning; the catalog model remains the sole readiness source. Creating this card does not approve unresolved contracts or deliver runtime code.

## Sources and scope

- [Catalog model](../catalog.json)
- [VP choices/readiness](../vp-map.md)
- [Feature coverage and dependencies](../feature-map.md)
- [Origin evidence](../../../agent/design-rethink/wave-3/roadmap-source.md#status)
- [Origin evidence](../../../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md#two-things-this-baseline-exists-to-prevent)

Requested release scope: Shared spec plus Go/.NET/Python realizations. The owner confirms the selected release before delivery; any narrower release must explicitly retain the omitted stack/variant work here.

## Dependencies and start condition

After wp-refactoring, wp-taskbox merge; owner selects bounded spec/stack release and accepts open contracts before implementation.

Requires TaskBox AND any one of HTTP client, gRPC client, Kafka producer OR RabbitMQ producer. Existing HTTP/gRPC can satisfy the adapter group; broker-output is conditional, not a mandatory package dependency. Guarded-write atomicity requires the same store. Explicitly distinguish cache-backed guarantees from persistent ones.

## Expected result

Resolve the named selection questions first, record accepted decisions in the owning skill, then deliver only the selected contract and stack scope with attach bindings, templates and executable examples. Preserve the existing layer/composition guarantees. This task completes when every selected artifact is verified, omitted work has an explicit retained disposition, and readiness is updated only with reviewed evidence. Its bounded package is reviewed into develop after its declared dependencies merge; the owner performs the merge.

## Validation

Run backlog ownership/link checks, model/view checks, reference/sync and affected attach/template/conformance checks. Run the selected stacks' executable examples, including applicable failure, cancellation and transaction boundaries; record unsupported combinations and skips explicitly. Verify dependency alternatives/conditions and declared readiness against the chosen release. A spec-only or partial delivery cannot claim all requested stack implementations passed.

## Open decisions

Stable VP name, publication/claim transaction and delivery contract remain open. Stable names for planned-* records are not selected here. The owner selects release scope; investigate and settle these choices before dependent implementation.
