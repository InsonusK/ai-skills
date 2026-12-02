# Diagram conformance — align architecture trees with the Mermaid contract

> Historical migration/review record. Preserve its original evidence dates and scope; current requirements belong to the owning skills, catalog model and backlog. Relocation does not rerun or certify its historical checks.


Anchor document and status, 2026-11-30. Executes [architecture-diagram-conformance](../../docs/service/backlog/architecture-diagram-conformance.md) on branch `architecture-diagram-conformance` off `rethink-architecture-design`.

## Outcome

Reconcile the published Mermaid source `library/design/mermaid-diagram.skill/mermaid-diagram.skill.md` and the consumed rule `library/common-workflow/architecture/design/vp-diagrams.skill.md` with the owner-supplied installed contract (updated 20261128: directory structures are `treeView-beta` diagrams with a mandatory `config` block, never indented plain text); convert every directory-structure illustration in the current architecture catalog to that form, preserving path/ownership meaning.

## Invariants

1. Scope is the current catalog only: `library/architecture/docs/`, `library/architecture/implementation/service/spec/`, `library/architecture/{dotnet,go,python}/`, plus the two shared diagram rules in `library/common-workflow/`. Old catalogs (`library/angular/`, `library/devops/`, ...) and ASCII flow/call schemes (glossary pages, ADRs) are untouched — flow diagrams stay as they are; only directory trees convert.
2. Every directory-structure illustration becomes a mermaid `treeView-beta` diagram carrying the exact `config` frontmatter block from the owner contract (`showIcons: true`, `themeVariables.treeView.labelColor '#888'`, `lineColor '#999'`). No tree remains as indented plain text anywhere in scope.
3. Meaning is preserved one-to-one: real and placeholder paths (`{Module}`, `{api}`), brace groups (`Core/{a,b}/`), alternatives (`routes.cs | Services.cs`), and ordering stay as written. A trailing column-aligned description becomes a `## {comment}` note on the same entry; ownership annotations (copied / copied-never-edited / application-specific) are never dropped.
4. A line naming two sibling directories (`features/  test/`) becomes two sibling entries, each carrying the shared note. A line naming an alternative pair stays one entry with the `|` separator.
5. `:::highlight` is used only where the source marks an entry for emphasis. Current sources carry no emphasis marks, so converted trees use none.
6. A tree with more than 5 entries lives in its own `.mmd` file in a `diagrams/` folder beside the markdown file and is embedded via `@import "./diagrams/{name}.mmd" {as="mermaid"}`; a tree of 5 entries or fewer may be an inline ```` ```mermaid ```` block with the same `config` block. Layout pages name their file `diagrams/{stack}.mmd`; skills name theirs `diagrams/file-layout.mmd`.
7. `vp-diagrams.skill.md` loses the text-tree rule and instead requires file layouts to follow `mermaid-diagram`; its description and checklist cannot recreate the obsolete format. `mermaid-diagram.skill.md` carries the owner contract content; its location, name and links do not change.
8. No path, ownership row, planned-placement meaning or architecture behavior changes; tables and prose outside the tree blocks stay as they are.

## Waves and status

| Wave | Artifacts | Classification | Status |
|---|---|---|---|
| 1 | `mermaid-diagram.skill.md`, `vp-diagrams.skill.md` | Modify (contract reconcile) | merged in one commit |
| 2 | `docs/service/layouts/{dotnet,go,python}.md` + 3 new `.mmd` | Modify + new diagrams | merged in one commit |
| 3 | 12 dotnet stack skills (`base-plateau-extension`, 11 `vp-*-in-dotnet`) | Modify + new `.mmd` | merged in one commit |
| 4 | 11 go stack skills (`base-plateau-extension`, 10 `vp-*-in-go`) | Modify + new `.mmd` | merged in one commit |
| 5 | 13 python skills (`base-plateau-in-python`, `base-plateau-extension`, 11 `vp-*-in-python`) + `spec/base-plateau-extension.skill` | Modify + new `.mmd` | merged in one commit |
| 6 | Residual guidance sweep, backlog status | Modify | merged in one commit |

Checks per wave: `python3 library/architecture/test/diagram-conformance/check.py` plus `node tmp/parse-mermaid.mjs` on every changed `.mmd` (mermaid 12.4.0, installed under the gitignored `tmp/`). A separate audit pass follows each wave before its commit. Each wave is one commit on `architecture-diagram-conformance`.
