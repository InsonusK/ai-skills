# Separate catalog tests and reports from architecture documentation

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: during PR #332 review, the owner found current-architecture-review.md and layout-placement.md difficult to distinguish from architecture documentation and remaining-task planning. The owner requires different homes for explanatory documentation and verification results: documentation explains the catalog and its architecture; test reports record what was checked and its result.

## Sources and scope

- [Service-root migration](second-kind-layout.md)
- [Current catalog](../../../README.md)
- [Current Service documentation](../README.md)
- [Current requirement/evidence review](../../../test/reports/service/current-architecture-review.md)
- [Generated placement report](../../../test/reports/service/layout-placement.md)
- [Catalog verification/tooling area](../../../agent)
- [Repository check entry point](../../../../../test/test.sh)

Inventory all catalog checks, test fixtures, machine verification inputs, generated reports and human audit/verification reports added under library/architecture. Create library/architecture/test as their common home and move verification support there, preserving coherent subdirectories and execution entry points. Cover existing design-wave, placement, diagram, conformance and other catalog validation artifacts; do not move only the two reports discussed in review. Classify each artifact by purpose before relocating it.

## Dependencies and start condition

Start after the Service implementation-root migration completes, using implementation/service paths. This task belongs to wp-refactoring and must finish before final package acceptance. It is not blocked by future runtime development or legacy cleanup.

## Expected result

Keep docs focused on explaining repository kinds, features, VPs, dependencies, layout and how the catalog is used. Keep reusable authoring procedures under authoring, implementation contracts/examples under their owning skills, and task context/order in backlog. Move verification reports, including the placement report and the verification parts of the current-scope review, under test. Split mixed documents so requirements, architectural decisions, procedures and task ownership do not exist only in a test report. Retain required ADR rationale with its owning skill.

A test report records the check, scope, result, relevant failures/skips, limitations and reproducible evidence. It must not imply unperformed checks passed or become the source of architecture requirements or planning. The owner wants concise evidence that the checked result is sound, rather than a second explanatory documentation set.

Repair all links, imports, relative path calculations, generated-output locations, test commands, manifests and repository/CI entry points; prevent stale references to the prior locations. Explain test execution and report locations in test/README.md and link that entry point from the catalog. Keep any non-verification tools outside test only with an explicit purpose recorded in the migration inventory. Tests shipped as part of executable VP examples/templates remain with those deliverables: they are application implementation assets, not tests of this catalog.

## Validation

Use a before/after artifact inventory to prove coverage and justify retained non-test artifacts. Run relocated checks, behavioral tests and repository link/sync checks from their supported entry points. Confirm generated reports are written under test and documentation navigation explains the catalog without requiring audit narratives. Preserve historical evidence dates and distinguish historical runs from newly executed checks. No application behavior change is required; run affected runtime checks if relocation changes delivery/build references.

## Open decisions

The destination and separation of responsibilities are agreed. This is a bounded classification and migration using those rules, so effort is low. If an artifact reveals a genuine unresolved ownership decision, record it rather than turning a report into a new architectural authority.

## Outcome

Catalog checks, fixtures and reports moved to architecture/test with 72 explicit artifact dispositions; mixed planning/requirements split to owning cards, maintenance tools documented separately. Relocated and repository checks pass; Owner merged PR #334 with stage PR #335.
