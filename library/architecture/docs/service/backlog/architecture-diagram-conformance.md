# Align current architecture diagrams with the Mermaid contract

Status: Completed

Workpackage: [wp-refactoring](README.md#wp-refactoring)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

The owner supplied the updated installed mermaid-diagram contract (updated 20261128), requiring treeView-beta directory diagrams with config. This branch still contains an older published source snapshot (updated 20261011) without that rule. Current language layout pages and many VP instructions use text trees, and their consumed vp-diagrams contract explicitly requires that conflicting form.

## Sources and scope

- [Current language layouts](../layouts)
- [VP diagram contract](../../../../common-workflow/architecture/design/vp-diagrams.skill.md)
- [Published Mermaid source to reconcile](../../../../design/mermaid-diagram.skill/mermaid-diagram.skill.md)
- [VP creation procedure](../../../authoring/architecture-vp-create.skill/architecture-vp-create.skill.md)

Cover directory-structure illustrations in current architecture docs/spec/stack instructions and the narrow shared diagram rules they consume, including reconciling the published Mermaid source with the owner-supplied contract. Do not relocate or generally rewrite old catalogs. Preserve path/ownership meaning and the separate conceptual and example call-flow diagrams.

## Dependencies and start condition

Low effort. The owner reserved execution for another model; this agent must not pick up the conversion. Apply the already selected treeView/config convention mechanically and coordinate path meaning with layout validation.

## Expected result

Reconcile the published mermaid-diagram source and consumed vp-diagrams rule with the owner-supplied contract, inventory affected current trees, convert them to configured treeView-beta diagrams and embed large diagrams through imports. Preserve actual paths, alternatives, planned placement and ownership annotations. Update owning checklist/example references so another agent cannot recreate the obsolete format.

## Validation

Parse every changed diagram with a supporting Mermaid version and inspect via Markdown Preview Enhanced as the owner requires. Verify imports, diagram paths and layout semantics, and run existing VP/documentation checks. State any unavailable graphical verification instead of claiming it passed.

## Open decisions

The installed contract is an owner-provided input, not a file to hand-edit or an instruction to retain competing sources; update its maintained library source. The rendering convention is already owner-selected; no new architecture behavior or permission for legacy retirement is implied.

## Outcome

The owner reassigned the task to this agent, releasing the reservation recorded in Dependencies and start condition. Executed on branch `architecture-diagram-conformance` under the bulk-authoring harness ([invariants and decisions](../../../test/diagram-conformance/INVARIANTS.md)):

- `library/design/mermaid-diagram.skill/mermaid-diagram.skill.md` carries the owner contract content (treeView-beta directory diagrams with the mandatory config block); `vp-diagrams.skill.md` lost the text-tree rule and now requires file layouts to follow it, so the obsolete format cannot be recreated from the checklist.
- All 41 directory-structure illustrations in the current catalog converted to configured `treeView-beta` diagrams: the three `docs/service/layouts/` pages (as `diagrams/{stack}.mmd` imports) and every dotnet/go/python/spec skill file layout (as `diagrams/file-layout.mmd` imports, inline where a tree has at most 5 entries). Paths, placeholders, alternatives and ownership annotations are preserved one-to-one; ASCII flow schemes in glossaries and ADRs stayed untouched.
- Validation: every changed diagram parses with mermaid 12.4.0; `library/architecture/test/diagram-conformance/check.py` passes (no text trees, config blocks, resolving imports, reconciled rules); per-wave entry audits confirmed no lost content. Graphical preview via Markdown Preview Enhanced was not available to the agent and is not claimed as verified.
