# Deliver the Common test conformance bundle

Status: Deferred

Workpackage: [wp-common-conformance](README.md#wp-common-conformance)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the reference Common bundle requires TestConformance with CucumberTest, CodeCoverageTest, MutationTest and TestReports; current sample scenarios do not prove this complete pipeline. This card owns delivery planning; the catalog model remains the sole readiness source. Creating this card does not approve unresolved contracts or deliver runtime code.

## Sources and scope

- [Catalog model](../catalog.json)
- [VP choices/readiness](../vp-map.md)
- [Feature coverage and dependencies](../feature-map.md)
- [Conformance testing contract](../../../../testing/core/solution-conformance-testing.skill/solution-conformance-testing.skill.md)

Requested release scope: Common baseline and dependent examples/templates for Go/.NET/Python, with shared testing contract. The owner confirms the selected release before delivery; any narrower release must explicitly retain the omitted stack/variant work here.

## Dependencies and start condition

After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation.

Keep the Common requirement mandatory. First select the bundled behavior/coverage/mutation/report contract and integration per stack, then deliver it in the baseline/template consumers. DomainLogic and AppLogging remain owned by existing foundations/logging; their current evidence is not a claim that the testing gap is closed.

## Expected result

Resolve the named selection questions first, record accepted decisions in the owning skill, then deliver only the selected contract and stack scope with attach bindings, templates and executable examples. Preserve the existing layer/composition guarantees. This task completes when every selected artifact is verified, omitted work has an explicit retained disposition, and readiness is updated only with reviewed evidence. Its bounded package is reviewed into develop after its declared dependencies merge; the owner performs the merge.

## Validation

Run backlog ownership/link checks, model/view checks, reference/sync and affected attach/template/conformance checks. Run the selected stacks' executable examples, including applicable failure, cancellation and transaction boundaries; record unsupported combinations and skips explicitly. Verify dependency alternatives/conditions and declared readiness against the chosen release. A spec-only or partial delivery cannot claim all requested stack implementations passed.

## Open decisions

Coverage/mutation thresholds, tools, report format and CI publication need an accepted scope. Existing testing skills are inputs, not evidence that integration is delivered. Stable names for planned-* records are not selected here. The owner selects release scope; investigate and settle these choices before dependent implementation.
