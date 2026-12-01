# Management metrics

Status: Deferred

Workpackage: [wp-metrics](README.md#wp-metrics)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the retained `planned-metrics` delivery intent in the catalog model and its evidence. The catalog records this choice as planned, with unresolved semantics retained below. This card owns delivery planning; the catalog model remains the sole readiness source. Creating this card does not approve unresolved contracts or deliver runtime code.

## Sources and scope

- [Catalog model](../catalog.json)
- [VP choices/readiness](../vp-map.md)
- [Feature coverage and dependencies](../feature-map.md)
- [Origin evidence](../../../implementation/service/spec/vp-health.skill/vp-health.skill.md#scope)

Requested release scope: Shared spec plus Go/.NET/Python realizations. The owner confirms the selected release before delivery; any narrower release must explicitly retain the omitted stack/variant work here.

## Dependencies and start condition

After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation.

Select metrics API and management hosting, including whether health is required or only shared hosting. No hard health prerequisite is approved. Select a stable VP name only when the contract is accepted.

## Expected result

Resolve the named selection questions first, record accepted decisions in the owning skill, then deliver only the selected contract and stack scope with attach bindings, templates and executable examples. Preserve the existing layer/composition guarantees. This task completes when every selected artifact is verified, omitted work has an explicit retained disposition, and readiness is updated only with reviewed evidence. Its bounded package is reviewed into develop after its declared dependencies merge; the owner performs the merge.

## Validation

Run backlog ownership/link checks, model/view checks, reference/sync and affected attach/template/conformance checks. Run the selected stacks' executable examples, including applicable failure, cancellation and transaction boundaries; record unsupported combinations and skips explicitly. Verify dependency alternatives/conditions and declared readiness against the chosen release. A spec-only or partial delivery cannot claim all requested stack implementations passed.

## Open decisions

Metric API, stable VP name and dependency on management hosting versus health remain open. Stable names for planned-* records are not selected here. The owner selects release scope; investigate and settle these choices before dependent implementation.
