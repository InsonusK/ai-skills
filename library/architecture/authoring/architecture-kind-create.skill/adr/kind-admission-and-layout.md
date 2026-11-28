---
name: kind-admission-and-layout
description: How should new repository families be admitted without confusing language or transport variants with kinds?
problem: How should new repository families be admitted without confusing language or transport variants with kinds?
decision: Admit kinds by accepted family baselines, resolve their target catalog locations, and create coherent maps and navigation before declaring admission complete.
status: accepted
tags:
  - stack
  - concern/architecture
  - concern/documentation
  - concern/documentation/adr
---

# Problem
How should new repository families be admitted without confusing language or transport variants with kinds?

# Selected variant
[[#Admit justified families using target catalog bindings]]

# Searched variants

## Admit justified families using target catalog bindings

**Selected.**

### Description
Admit kinds by accepted family baselines, resolve their target catalog locations, and create coherent maps and navigation before declaring admission complete.

### Benefits
- Reusable admission works across catalogs.
- New languages and CLI interfaces do not duplicate existing Service architecture.

### Costs
- The current flat Service catalog needs a guarded one-time move before its second kind, followed by removal of all active temporary instructions by the procedure owner when its own catalog finishes that transition; an external consumer migration does not retire the shared source.

## Treat every language or interface as a kind

### Description
Declare independent kinds for Go, Python, CLI and HTTP.

### Benefits
- Simple local filtering by deployment syntax.

### Costs
- Shared features and VP guarantees are duplicated across artificial families.

## Require a universal Service layout in every target

### Description
Always move a Service kind to fixed implementation roots before any admission.

### Benefits
- One procedural path.

### Costs
- Unrelated or already organized catalogs are forced into a migration they do not need.
