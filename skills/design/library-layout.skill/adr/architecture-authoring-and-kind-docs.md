---
name: architecture-authoring-and-kind-docs
description: Bind the shared architecture documentation contract to this repository's catalog layout
problem: This repository needs concrete locations for reusable authoring skills, kind documentation and VP deliveries without making those locations part of the shared documentation contract.
decision: Use library/architecture as this repository's catalog root, keeping reusable authoring in authoring and kind documentation in docs/kind while retaining the current single-kind implementation roots.
status: accepted
tags:
  - stack
  - concern/documentation
  - concern/documentation/adr
---

# Problem
The shared architecture-documentation contract applies both here and in other repositories. This repository still needs its own binding to published library paths and local tooling. The earlier version of this ADR mixed that binding with the shared documentation semantics; those semantics now have their owning ADR in architecture-documentation, while this accepted record retains the local placement decision.

# Selected variant
[[#Bind the shared contract under library architecture]]

# Searched variants

## Bind the shared contract under library architecture

**Selected.**

### Description
Use library/architecture as this repository's catalog root. Publish architecture-documentation and the reusable kind/map/VP creation procedures under authoring; keep kind documentation under docs/{kind}. Only Service is currently declared, with VP specs in spec and stack realizations in {stack}. Its future second-kind relocation remains a repository migration task rather than a requirement of the shared documentation contract. Reusable procedures stay in library even when used here; only this repository's placement/configuration extensions belong in skills. The owner selected authoring rather than design to avoid UI-design ambiguity.

### Benefits
- Repository-specific placement has an explicit local owner.
- Other repositories receive the reusable contract without inheriting this repository's paths or transition state.
- Current Service implementations need no unrelated relocation during documentation review.

### Costs
- Local bindings and consumers must be updated when this catalog is reorganized.
- Per-kind implementation roots require coordinated registry, reference and tooling bindings. The original flat-Service transition was completed by the Service migration task.

## Put reusable authoring procedures only in local skills

### Description
Keep the architecture documentation and creation procedures in this repository's own skills tree.

### Benefits
- The local workflow can refer to this repository's paths directly.

### Costs
- Other repositories cannot receive and apply the shared authoring procedures.
- Shared rules and local configuration become coupled again.

## Move all implementation roots immediately

### Description
Move Service to implementation/service during this documentation change.

### Benefits
- The multi-kind implementation structure is established early.

### Costs
- Broad path changes obscure the documentation contract review before a second family needs them.
