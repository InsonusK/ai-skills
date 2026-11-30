# Normalize accepted ADR status after the architecture transition

Status: Deferred

Workpackage: [wp-legacy-migration](README.md#wp-legacy-migration)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: while reviewing the Declared status column in PR #319, the owner agreed to normalize ADR metadata after the architecture transition. At that point the remaining active ADRs should describe accepted decisions. A missing status field in an older record does not itself mean the decision was never accepted.

## Sources and scope

- [Active decision index](../decisions.md)
- [Legacy architecture migration](legacy-architecture-retirement.md)
- [ADR writing contract](../../../../design/adr-create.skill/adr-create.skill.md)
- [Index generator and checks](../../../agent/design-rethink/wave-3/catalog.py)

Cover surviving active ADRs in the reorganized architecture catalog and the shared layer/client records included by its decision index. Historical/superseded records retain their own disposition; unrelated repository ADRs are outside this task.

## Dependencies and start condition

Start after the legacy architecture migration/retirement has finished and the surviving decisions have been classified as accepted. This does not depend on creating a future second kind. Any surviving proposal or unresolved decision must be resolved separately before it can enter the accepted active set; do not approve it merely to finish metadata cleanup.

## Expected result

Set explicit status: accepted on every confirmed accepted active ADR that lacks it. Preserve decision contents, considered variants, ownership and rationale. Keep superseded records as history under the owning skill's archival convention and reachable through their replacing ADRs, rather than treating history as active guidance or changing it to accepted. Regenerate the index and align its display with the now-uniform accepted active set.

## Validation

Check that every active indexed ADR explicitly has accepted status and that historical/superseded records do not appear as active entries. Verify replacement links, owning-skill registration, index freshness and ADR conformance. Add a scoped regression check so missing status cannot reappear in the migrated active set. Review a metadata-focused diff; no architecture decision or runtime behavior should change.

## Open decisions

The target accepted status and post-transition timing are agreed. The migration inventory must establish which records survive; acceptance of a still-unresolved decision is not part of this low-effort normalization task.
