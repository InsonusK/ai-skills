# Verify aggregate layout ownership and compatible VP placement

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

The original layout contract promised mechanical ownership/path collision checks. Existing wave-2 validation checks referenced spec names, links and selected Client/Service parity; it does not prove that aggregate VP placements compose without conflicting owners.

## Sources and scope

- [Original layout invariants](../../../test/design-rethink/INVARIANTS.md#complete-layout-views-and-base-capabilities)
- [Current structural check](../../../test/design-rethink/wave-2/check.py)
- [Aggregate layouts](../layouts)
- [Maintained placement input](../../../test/layout-placement/placements.json)
- [Placement gate and behavioral tests](../../../test/layout-placement/check.py)
- [Behavioral regression tests](../../../test/layout-placement/test_placement.py)
- [Derived evidence and limits](../../../test/reports/service/layout-placement.md)
- [Composition contract](../../../implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md)

Cover current Go/.NET/Python aggregate placements and the actual example/template elements they describe, respecting optional branches, replacement alternatives and legitimately shared files. The audit found a missing check, not proof of an existing runtime collision.

## Dependencies and start condition

Can start independently within wp-refactoring against the already recorded ownership/checking requirement. Coordinate source ownership with the diagram conversion, without inferring paths from display formatting alone.

## Expected result

Choose one maintained placement/ownership input tied to real delivery evidence and validate its rendered layout views. Detect unknown owners, missing delivered paths, inconsistent placements and incompatible simultaneous ownership; permit documented shared composition and mutually exclusive alternatives. Keep planned/unresolved paths distinct from delivered ones.

## Validation

Run positive compositions and negative probes for an unknown owner, missing delivered path and incompatible collision; prove a documented shared file and an excluded alternative do not fail falsely. Validate freshness and links of affected layouts. Do not replace this proof with filename-link coverage or claim an all-VP runnable composition.

## Open decisions

A small implementation format is routine; conflicts requiring a new composition guarantee belong to the attach task. If the original mechanical guarantee cannot be met, seek an explicit revised requirement instead of silently weakening it.

## Outcome

Delivered a maintained placement model and gate covering 42 example contexts, 1188 introduced-file claims, 208 template placements and 309 allowed edit/deletion contributions. The gate resolves ownership-table labels to physical paths, checks concrete required evidence and template targets, rejects fixed conflicts, preserves original edit owners and records application integration points without promising automatic composition. Eighteen behavioral tests and independent source/model review pass; the gate is part of the design and repository checks. Directory diagrams, runtime source, templates and scenarios were not changed.
