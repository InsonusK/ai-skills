---
name: choice-and-delivery-state
description: How can a catalog show planned choices without confusing applicability and delivery readiness?
problem: How can a catalog show planned choices without confusing applicability and delivery readiness?
decision: Admit a VP by its choice contract and feature scope, recording applicable languages separately from explicit spec and language realization readiness.
status: accepted
tags:
  - stack
  - concern/architecture
  - concern/documentation
  - concern/documentation/adr
---

# Problem
How can a catalog show planned choices without confusing applicability and delivery readiness?

# Selected variant
[[#Record choices and independent delivery evidence]]

# Searched variants

## Record choices and independent delivery evidence

**Selected.**

### Description
Admit a VP by its choice contract and feature scope, recording applicable languages separately from explicit spec and language realization readiness.

### Benefits
- Planned work remains discoverable.
- Spec-only and partially delivered choices do not imply every stack is ready.

### Costs
- Readiness evidence must be maintained when the delivery changes.

## Discover choices only from delivered skill files

### Description
List only existing spec and stack folders and infer completion from their presence.

### Benefits
- Minimal manual records.

### Costs
- Future capabilities disappear and placeholder files look complete.

## Share one readiness flag per VP

### Description
Mark a choice implemented as soon as any spec or realization exists.

### Benefits
- A compact status table.

### Costs
- Consumers cannot distinguish an available contract from an executable stack implementation.
