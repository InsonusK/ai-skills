# TreeView migration — anchor document, status, decisions

Migration: every directory-structure description in the active skill areas becomes a mermaid
`treeView-beta` diagram per `library/design/mermaid-diagram.skill.md` (PR #320).

## Scope (agreed)

In scope — box-drawing (`├── └── │`) and plain-indented directory trees:
- `library/common-workflow/` — 4 files (plateau-create-by-solutions examples ×2, documentation-for-ai-agents ×2 blocks, documentation-for-human ×2 blocks)
- `library/develop/` — 3 files (app-layers-in-{dotnet,go,python})
- `library/devops/core/` — 1 file (devops-project-version)
- `library/architecture/spec/` — 1 file (base-plateau-extension, side-by-side → two trees)
- `library/architecture/dotnet/` — 12 files
- `library/architecture/go/` — 12 files
- `library/architecture/python/` — 13 files
- `library/ansible/` — 4 files (ansible-architecture, ansible-general-requirements, ansible-role-requirements ×3 blocks, ansible-task-list-requirements)

Out of scope (agreed):
- Old catalogs `library/{angular,dotnet,go,python}/architecture/` — frozen per ADR `architecture-catalog-in-one-directory`.
- Non-directory trees: dependency-arrow diagrams (`develop/dotnet/app-layers-in-dotnet.skill/adr/commands-project-and-service-interfaces.md`), flow diagrams in glossary files (`base-plateau-in-*/glossary/logging.md`, `error-kind.md`).
- `.agents/skills/`, `.claude/skills/` — generated copies, refreshed by `aism sync`.

## Invariants

1. Every converted tree is a `treeView-beta` diagram with the exact mandatory `config` block from
   `library/design/mermaid-diagram.skill.md` (`showIcons`, `labelColor: '#888'`, `lineColor: '#999'`).
2. A tree with more than 5 entries lives in `diagrams/structure.mmd` (or `diagrams/structure-{name}.mmd`
   when the file has several) beside the markdown file, embedded via
   `@import "./diagrams/structure.mmd" {as="mermaid"}`. A tree with ≤5 entries is an inline ```` ```mermaid ```` block.
3. One entry per line: a line listing several files (`HttpConfig.cs  HttpServer.cs  HttpDocs.cs`) splits
   into one line per file; the shared comment moves to the group or repeats where it differs.
4. Aligned trailing comments, `← comment`, and `# comment` all become `## {comment}` on the same line.
   Continuation lines (a comment wrapped to the next line) merge into the entry's `##` comment.
5. No `:::highlight` is added mechanically — only where the source already emphasizes an entry.
6. Placeholders (`{contract-name}`, `{package}`, `{{ role_name }}`, `...`) are kept verbatim.
7. Side-by-side two-column trees (base-plateau-extension ×3) merge into ONE treeView diagram with the
   real common root — the columns are siblings of one application tree, not two trees: go roots at
   `internal/` (`command/`, `api/http/`), python at `src/{package}/`, spec keeps two top-level roots
   (`command/`, `api/{kind}/`) because the spec names no concrete root. Pseudo-code following the
   tree (go `cmd/{app}/main.go`, python `main.py` comments) is not part of the tree and becomes its
   own fenced code block.
8. Every changed skill file gets `updated: 20261128` in frontmatter (files without frontmatter keep
   not having it).
9. Prose around the converted block is unchanged; the `@import` line or inline block replaces exactly
   the old fenced block.
10. Blank-line-separated sections inside one old tree (ansible role layouts) stay separate roots or
    separate trees, whichever keeps the original grouping readable.

## Checks (test/treeview-migration/check.sh — must exit 0 after each wave)

- C1: no `├ └ │` inside fenced code blocks in scope directories.
- C2: no remaining plain-indented tree block (heuristic: ≥4 indented name-lines, ≥60% of a block).
- C3: every `treeView-beta` diagram (inline or `.mmd`) carries the mandatory `config` block.
- C4: every `@import ... {as="mermaid"}` target exists.
- C5 (ground truth): `mermaid.parse` (mermaid 12.4.0, headless) accepts every `.mmd` file and every
  inline mermaid block in scope. Setup: `npm ci` in `test/treeview-migration/validate/`.
- C6: `bash test/test.sh` exits 0 at the end of the task.

## Waves

| Wave | Files | Status |
| ---- | ----- | ------ |
| 0 — harness (this file, checks, validator) | test/treeview-migration/ | done |
| 1 — common-workflow + develop + devops | 8 files, 10 blocks | done |
| 2 — architecture/spec + dotnet | 13 files | done |
| 3 — architecture/go | 12 files | done |
| 4 — architecture/python | 13 files | pending |
| 5 — ansible | 4 files, 6 blocks | pending |

## Decisions log

- 2026-11-28 Scope limited to active areas; old catalogs frozen per ADR (user decision).
- 2026-11-28 Side-by-side trees → два отдельных дерева (user decision), пересмотрено на ревью:
  колонки — соседи одного дерева приложения (`internal/command` + `internal/api/http`), поэтому
  ОДНА диаграмма с реальным общим корнем; в spec два корня верхнего уровня, т.к. конкретного корня нет.
- 2026-11-28 Ansible playbook trees count as directory structures (user decision).
- 2026-11-28 Ground truth via `mermaid.parse` headless (jsdom); mermaid-cli's Chromium cannot start
  in the dev container (missing libatk), so SVG rendering is not the gate — syntax parse is.
- 2026-11-28 `treeView-beta` confirmed real: mermaid 12.4.0 parses the skill's example as
  `diagramType=treeView`.
- 2026-11-28 A merged `features/  test/` line (two folders, one shared comment) splits into two
  lines, each carrying the original comment verbatim — no new wording invented.
