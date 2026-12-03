# Audit shared guidance and retire unsupported backend catalogs

Status: Needs decision

Workpackage: [wp-legacy-migration](README.md#wp-legacy-migration)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

The owner clarified on 2026-12-03 that the previous Go/.NET/Python VP implementations are not viable, cease to be supported and will be removed. The current backend authority is library/architecture/implementation. The earlier proposal to keep backend legacy maintenance or require equivalent replacements is superseded. The owner explicitly excluded Angular and Ansible from this removal scope.

## Sources and scope

- Retire [old Go](../../../../go/architecture), [old .NET](../../../../dotnet/architecture) and [old Python](../../../../python/architecture), including their private examples/templates/tests/tooling.
- Classify [shared architecture guidance](../../../../common-workflow/architecture) and [common development guidance](../../../../common-workflow/develop) separately; keep only valid current or supported-family responsibilities under explicit owners.
- [Current implementation](../../../implementation) and [stage-2a decisions](../../../test/legacy-migration/authoring/REVIEW.md).
- Angular/Ansible remain outside the implementation-retirement scope; do not invent Service replacements for them.

## Dependencies and start condition

The refactoring gate and execution anchor are accepted: owner-merged PR #355 includes #356/#357. Stage 2a supplies exact authoring decisions before dependent semantic work. The backend retirement itself is now owner-authorized and does not await proof of equivalent current VP delivery or another maintenance/cutover approval.

## Expected result

1. Inventory scoped sources, identify surviving current/supported consumers and extract or rehome only their still-valid contracts, references and shared guidance.
2. Remove unsupported backend trees and backend-only support in bounded, reviewed slices. References inside retiring bundles disappear with them; do not migrate or keep those consumers alive.
3. Repair active selections, current generator/model/index inputs and surviving links. Existing current shared-reference path/ADR constraints are distinct from backend implementation support.
4. Remove obsolete instructions and execution-only files, record actual task/WP acceptance and update backlog. Missing current capabilities remain in their own workpackages and do not block rejected-code retirement.

## Validation

Validate exact deletion manifests, supported-source references/selections, sync and current architecture gates. Run affected current runtime checks if current delivered code/templates change. Do not build old backend solutions, relocate their tests or compare guarantees against implementations that the owner discontinued. Git history can preserve obsolete implementation provenance; it does not require a live maintenance copy.

## Open decisions

The retirement scope and end of backend support are settled. Remaining authoring decisions, including the proposed current base lifecycle owner and exact shared-rule/asset destinations, are in stage 2a. A shared dependency kept for supported Angular must identify that consumer; it cannot reintroduce a general backend legacy hold.
