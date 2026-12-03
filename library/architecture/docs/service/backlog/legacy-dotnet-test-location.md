# Retire old .NET test artifacts with the unsupported catalog

Status: Deferred

Workpackage: [wp-legacy-migration](README.md#wp-legacy-migration)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md)

## Context

The sibling test-project convention remains valid for current .NET development. On 2026-12-03 the owner discontinued the entire old .NET architecture implementation. None of its projects are to be maintained or relocated, so the former legacy test-layout migration is superseded by catalog retirement.

## Sources and scope

- [Current test-location convention](../../../../testing/dotnet/cucumber-testing-in-dotnet.skill/adr/test-location.md).
- [Unsupported old .NET catalog](../../../../dotnet/architecture), including test projects, solution entries, creation templates and commands.
- [Supported current .NET implementation](../../../implementation/service/dotnet).

## Dependencies and start condition

Close this card with the verified old-catalog removal slices under the owning retirement task. Do not start a sibling relocation or old-solution maintenance pass. Current implementation test locations are outside this card.

## Expected result

Remove the old test artifacts with their production tree and repair any surviving references. Record the outcome explicitly as retirement by the owner's scope decision, not as successful project relocation. Keep the card open until the relevant removal/reference evidence is available.

## Validation

Check scoped file removals and surviving source/selection references; run current gates and affected current delivery checks when changed. No restore/build/run of discontinued .NET test projects is required.

## Open decisions

No old .NET artifacts survive. Only the exact bounded removal slices and their evidence remain; the existing current test convention is unchanged.
