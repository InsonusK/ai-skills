---
name: kind-admission-and-layout
description: How should new repository families be admitted without confusing language or transport variants with kinds?
problem: How should new repository families be admitted without confusing language or transport variants with kinds?
decision: Admit kinds by accepted family baselines, resolve their target catalog locations, and create coherent maps, per-kind implementation roots and navigation before declaring admission complete.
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
Admit kinds by accepted family baselines, resolve their target catalog locations, and create coherent maps, per-kind implementation roots and navigation before declaring admission complete.

### Benefits
- Reusable admission works across catalogs.
- New languages and CLI interfaces do not duplicate existing Service architecture.

### Costs
- Every declared kind needs explicit implementation/{kind}/spec and implementation/{kind}/{stack} bindings; planned deliveries must remain distinct from implemented ones.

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
