---
name: portable-validation
description: Deliver repeatable syntax and convention validation with the diagram skill
problem: Consumers cannot reuse repository-private migration checks
decision: Ship a portable Node script and locked dependencies inside the Human Dir skill
status: accepted
tags:
  - stack
  - concern/documentation/adr
---

# Problem
Diagram syntax and machine-checkable conventions need a permanent reusable check independent of a consumer's repository paths, branches or migration history.

# Selected variant
[[#Skill-owned script]]

# Searched variants

## Skill-owned script
**Selected.**

### Description
Deliver the validator and dependency lock under scripts, convert the skill to Human Dir and let each consumer select its source files. A headless DOM supplies Option before Mermaid is imported. Markdown fences distinguish illustrative imports from real embeds. Unsupported inline counting fails with an extraction instruction; manual limitations remain explicit.

### Benefits
- One implementation of syntax, config, imports, supported size and sequence checks.
- Consumers can reproduce checks with Node and npm ci without private repository files.

### Costs
- Requires a Node runtime and installed locked dependencies.
- Parsing does not establish visual readability or architecture correctness.

## Repository-only migration checker

### Description
Keep parsing and conventions in a repository-specific script selected by a branch diff.

### Benefits
- No skill relocation.

### Costs
- Consumers cannot reuse it and normal validation depends on a historical branch.
