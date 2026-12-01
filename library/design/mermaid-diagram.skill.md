---
name: mermaid-diagram
description: How to draw mermaid diagrams — large diagrams as separate .mmd files embedded via @import, sequence diagrams with numbered steps, directory structures as treeView diagrams
whenToUse: when you draw a mermaid diagram in a markdown file — a flow, a sequence, or a directory structure — inline or as a separate .mmd file
updated: 20261130
tags:
  - stack
  - concern/documentation
---

# Goal
- Every sequence diagram with more than 3 lifelines, and every other diagram with more than 5 elements, stored as its own `*.mmd` file in a `diagrams` folder beside the markdown file and embedded with `@import ... {as="mermaid"}`.
- Every sequence diagram with numbered steps and lifeline activation bars.
- Every directory structure drawn as a mermaid `treeView-beta` diagram with the mandatory `config` block, never as indented plain text.

# Core Principle
- **Inline small, file when big** - A diagram stays inline while the markdown around it still skims; past the size threshold it becomes its own `.mmd` file, embedded via `@import`.
- **Structure is drawn, not listed** - A directory tree is a `treeView-beta` diagram, so it renders with hierarchy cues everywhere and still diffs as text.

# Rule
## MUST

### Large diagrams live in separate .mmd files
Store a sequence diagram with more than 3 lifelines, or any other diagram with more than 5 elements, in its own `*.mmd` file inside a `diagrams` folder beside the markdown file, and embed it with the `@import` directive.
```example
@import "./diagrams/diagram-name.mmd" {as="mermaid"}
```
- Risk: a large inline mermaid block renders inconsistently across markdown viewers and buries the document's prose.
- Fix: move the diagram source into `diagrams/{diagram-name}.mmd` and embed it via `@import ... {as="mermaid"}`.

### Preview diagrams with Markdown Preview Enhanced
Render previews in VS Code through the `shd101wyy.markdown-preview-enhanced` extension, opened via the `Markdown Preview Enhanced: Open Preview to the Side` command — never the built-in Markdown Preview.
- Risk: the built-in preview does not resolve the `@import` directive, so the diagram area shows raw text or nothing.
- Fix: install the extension and open the preview via its command.

### Number sequence diagram steps
Number the steps of every sequence diagram, preferably with mermaid's `autonumber`, and show activation and deactivation of lifelines.
- Risk: unnumbered steps force prose references like "the third call" that drift when the diagram changes; without activation bars the reader cannot see a lifeline's span of control.
- Fix: add `autonumber` after the `sequenceDiagram` line and use `activate`/`deactivate` or the `+`/`-` shorthand on messages.

### Draw directory structures as treeView diagrams
Describe a directory structure as a mermaid `treeView-beta` diagram with the `config` frontmatter block always present, `:::highlight` marking an entry that needs emphasis, and `## {comment}` appending a note to an entry.
```mermaid
---
config:
  treeView:
    showIcons: true
  themeVariables:
    treeView:
      labelColor: '#888'
      lineColor: '#999'
---
treeView-beta
    src/
        App.tsx :::highlight ## main component
        utils.ts
    Dockerfile
    notes.txt
    README.md
```
- Violation: a directory tree pasted as an indented plain-text code block; a `treeView-beta` diagram without the `config` block.
- Risk: a plain-text tree renders without hierarchy cues; without `config` the default theme renders the tree's lines and labels unreadable, so the diagram loses its content.
- Fix: copy the `config` block from the example unchanged; add `:::highlight` and `## {comment}` only where they carry meaning.

# Check list
- [ ] A sequence diagram with more than 3 lifelines, or another diagram with more than 5 elements, lives in a separate `*.mmd` file under `diagrams/`, embedded via `@import ... {as="mermaid"}`.
- [ ] The preview was checked via Markdown Preview Enhanced, not the built-in Markdown Preview.
- [ ] Every sequence diagram numbers its steps (`autonumber`) and shows lifeline activation and deactivation.
- [ ] Every directory structure is a `treeView-beta` diagram with the `config` block present, not indented plain text.
- [ ] `:::highlight` and `## {comment}` are used only where they carry meaning.
