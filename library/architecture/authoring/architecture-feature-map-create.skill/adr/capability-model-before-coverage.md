---
name: capability-model-before-coverage
description: How should feature admission preserve family guarantees when VP implementations are incomplete?
problem: How should feature admission preserve family guarantees when VP implementations are incomplete?
decision: Derive and preserve the capability model from intended family guarantees and a concrete baseline, then record VP coverage and delivery gaps separately.
status: accepted
tags:
  - stack
  - concern/architecture
  - concern/documentation
  - concern/documentation/adr
---

# Problem
How should feature admission preserve family guarantees when VP implementations are incomplete?

# Selected variant
[[#Keep capability classification independent of implementation coverage]]

# Searched variants

## Keep capability classification independent of implementation coverage

**Selected.**

### Description
Derive and preserve the capability model from intended family guarantees and a concrete baseline, then record VP coverage and delivery gaps separately.

### Benefits
- Unimplemented common features remain visible.
- One capability can be refined by several VPs without becoming a file inventory.

### Costs
- Classification needs reviewed requirements and a representative layout rather than filename discovery alone.

## Derive features from existing VP files

### Description
Treat each delivered VP as a feature and build the hierarchy around the current implementation tree.

### Benefits
- Fast automated inventory.

### Costs
- Missing implementations disappear from the family model.
- Packaging decisions replace capability and prerequisite semantics.

## Copy a fixed Service model everywhere

### Description
Require every catalog kind to reuse one Service capability hierarchy.

### Benefits
- Uniform diagrams across catalogs.

### Costs
- Other families inherit guarantees and elements they do not have.
