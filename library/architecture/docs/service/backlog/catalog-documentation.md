# Organize kind-specific architecture documentation

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: owner review of PR #319 found that the feature map had been derived from VP packaging. The owner clarified three parts: authoring procedures, per-kind catalog documentation, and VP implementations. Service is the only declared kind; CLI belongs within that family.

## Sources and scope

- [Documentation index](../../README.md)
- [Service index](../README.md)
- [Service feature reference](../../../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md)

## Dependencies and start condition

Current PR #319 implements the agreed documentation shape. Review the two maps and this task queue before creating authoring skills or moving executable VP roots.

## Expected result

Keep one kind registry, feature-map with dependencies/VP/language coverage, VP-map with applicable languages and explicit spec/stack status, and an ordered queue with complete task cards. Supporting layouts/ADR/dependency pages stay reachable. Existing spec/stack paths remain unchanged.

## Validation

Validate reference feature preservation, map reciprocity, explicit status/evidence, links/anchors, task/index correspondence, Mermaid parsing and repository checks. Do not infer completion from file existence.

## Open decisions

The owner accepted this documentation shape by merging PR #319. Further kind admission and implementation moves remain separate tasks.

## Outcome

Accepted in PR #319. The four authoring procedures can now implement the reviewed documentation shape; current Service implementation roots remain unchanged.
