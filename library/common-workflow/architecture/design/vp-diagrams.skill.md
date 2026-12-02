---
name: vp-diagrams
description: How a variation point of the architecture catalog is drawn — mermaid only for what flows or connects, the concept in its spec skill without classes or a language, one call of the example in each stack extension, each part with its real class and file, a treeView diagram for a file layout, and every diagram parsed before it is committed
whenToUse: when you create or revise a variation point's spec or stack skill, or draw or review a diagram of one
updated: 20261202
tags:
  - stack
  - concern/architecture
  - concern/documentation
---

# Goal
- **A variation point read at a glance** - A reader sees from its diagrams how a variation point works before reading its rules: the concept in the spec skill, one real call in each stack extension, each part with the file that holds it.

# Core Principle
- **Two levels, one tool** - The spec skill shows the idea with no language in it; the stack extension shows the same idea as the example really runs it. Both are mermaid, so they read alike, diff as text, and are drawn the way [mermaid-diagram](library/design/mermaid-diagram.skill/mermaid-diagram.skill.md) says.

# Rule

## MUST

### Draw the concept in the spec skill
Draw in `spec/{vp}.skill/diagrams/concept.mmd` the parts of the variation point and how a call passes them, naming roles (service, adapter, fixed code) and no class, package, or language, and import it in Core Principle: a `flowchart` for how the parts connect, a `sequenceDiagram` when the order of the steps is the idea.
- Violation: a class name in a spec diagram; an ASCII scheme of a flow.
- Risk: a concept tied to one stack reads as that stack's rule; a scheme in ASCII cannot be rendered and drifts in width with every edit.
- Fix: `vp-client-retry`'s `concept.mmd`: a `sequenceDiagram` of the call, the loop, and the outcome.

### Draw one call of the example in each stack extension
Draw in `{stack}/{vp}-in-{stack}.skill/diagrams/example-flow.mmd` a `sequenceDiagram` of one call of the example, numbered, with activations, each participant the real class and the file that holds it, relative to the example's root (`participant Retry as retry.Middleware<br/>internal/infrastructure/client/middleware/retry/retry.go`), its error paths as notes at the part that decides them, and import it in the Example section.
- Violation: names that are not in the example; every branch drawn as its own arrows through every layer.
- Risk: a diagram without its files leaves the reader searching for the code it describes; a diagram whose names are not the code's sends them after classes that do not exist; a diagram of every branch is read by nobody.
- Fix: one path through the parts; the outcomes are notes.

### Draw a file layout as a treeView diagram
Draw the layout of a variation point's files as a mermaid `treeView-beta` diagram with the `config` block, as [mermaid-diagram](library/design/mermaid-diagram.skill/mermaid-diagram.skill.md) requires — inline while it has at most 5 entries, in `diagrams/file-layout.mmd` embedded via `@import` past that.
- Risk: a file tree pasted as indented plain text renders without hierarchy cues, and it contradicts the diagram contract the catalog consumes.
- Fix: each entry keeps its `path` and its `## what it holds` note; everything that flows or connects stays a flow or sequence diagram.

### Parse every diagram before committing it
Parse each new or changed `.mmd` with mermaid's own parser.
- Risk: a diagram that does not parse shows an error where the reader expects the picture, and no scenario catches it.
- Fix: `mermaid.parse` of each file, or the preview of Markdown Preview Enhanced.

# Check list
- [ ] The spec skill imports `diagrams/concept.mmd`, with roles and no class names.
- [ ] Each stack extension imports `diagrams/example-flow.mmd` in Example; each participant names its real class and its file.
- [ ] No flow is drawn in ASCII; file layouts are `treeView-beta` diagrams with the `config` block.
- [ ] Every diagram parses.
