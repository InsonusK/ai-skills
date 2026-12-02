---
name: mermaid-diagram
description: How to draw mermaid diagrams — large diagrams as separate .mmd files embedded via @import, sequence diagrams with numbered steps, directory structures as treeView diagrams
whenToUse: when you draw a mermaid diagram in a markdown file — a flow, a sequence, or a directory structure — inline or as a separate .mmd file
updated: 20261202
adr:
  - adr/portable-validation.md
  - adr/confirm-automation-integration.md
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

# Workflow
Run [validate.mjs](./scripts/validate.mjs) with Node >=24 after `npm ci --prefix /path/to/mermaid-diagram.skill/scripts`; for example, `node /path/to/mermaid-diagram.skill/scripts/validate.mjs --root /path/to/project docs guide.md` checks Markdown and standalone `.mmd` recursively and reports diagram/file/failure counts with a nonzero exit on failure. Paths after `--root` resolve from that root; explicit unsupported files, unreadable imports, malformed fences and empty invocations fail. Directory scans select `.md`/`.mmd`, skipping symlinks, `.git` and `node_modules`.

# Rule
## MUST

### Large diagrams live in separate .mmd files
Store a sequence diagram with more than 3 lifelines, or any other diagram with more than 5 elements, in its own `*.mmd` file inside a `diagrams` folder beside the markdown file, and embed it with the `@import` directive.
```example
@import "./diagrams/diagram-name.mmd" {as="mermaid"}
```
- Risk: a large inline mermaid block renders inconsistently across markdown viewers and buries the document's prose.
- Fix: move the diagram source into `diagrams/{diagram-name}.mmd` and embed it via `@import ... {as="mermaid"}`.

### Validate machine-checkable conventions
Run the validator in [Workflow](#workflow) on the delivered diagrams and their Markdown owners; see [portable-validation](./adr/portable-validation.md).
- Risk: valid-looking sources can contain broken imports, parser errors or conventions that only fail when a consumer opens them.
- Fix: resolve every failure; the validator parses Mermaid, checks real embeds outside fences, explicit treeView config, inline flowchart/treeView/sequence size and sequence numbering plus the presence of activation/deactivation. Inline types without supported size counting fail with an extraction instruction. Other standalone types receive syntax checks with manual size semantics reported. Plain-text tree detection is conservative; review uncertain illustrations explicitly. Graphical readability, architecture correctness, real project correspondence and activation coverage per branch remain manual checks.

### Ask before integrating the validator into test automation
When the repository runs tests in CI/CD or provides a test command or script, ask the user whether to add Mermaid validation to those workflows and/or test entry points before changing them, unless that integration is already authorized.
- Risk: silently adding a validation gate changes the project's automation, dependencies and test duration without the user's choice.
- Fix: identify the existing entry points and propose the concrete CI/CD and/or test-script targets; follow the user's answer, reusing any authorization already given. Decision recorded in [confirm-automation-integration](./adr/confirm-automation-integration.md).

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
    README.md
```
- Violation: a directory tree pasted as an indented plain-text code block; a `treeView-beta` diagram without the `config` block.
- Risk: a plain-text tree renders without hierarchy cues; without `config` the default theme renders the tree's lines and labels unreadable, so the diagram loses its content.
- Fix: copy the `config` block from the example unchanged; add `:::highlight` and `## {comment}` only where they carry meaning.

# Check list
- [ ] The validator passes on delivered diagrams and their Markdown owners; manual limitations are reported separately.
- [ ] Existing test automation was handled per [Ask before integrating the validator into test automation](#ask-before-integrating-the-validator-into-test-automation).
- [ ] A sequence diagram with more than 3 lifelines, or another diagram with more than 5 elements, lives in a separate `*.mmd` file under `diagrams/`, embedded via `@import ... {as="mermaid"}`.
- [ ] The preview was checked via Markdown Preview Enhanced, not the built-in Markdown Preview.
- [ ] Every sequence diagram numbers its steps (`autonumber`) and shows lifeline activation and deactivation.
- [ ] Every directory structure is a `treeView-beta` diagram with the `config` block present, not indented plain text.
- [ ] `:::highlight` and `## {comment}` are used only where they carry meaning.
