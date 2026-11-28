---
name: architecture-authoring-and-kind-docs
description: Separate architecture authoring procedures, kind documentation and VP deliveries
problem: A single flat documentation/skill catalog mixes procedures, product capabilities, implementation status and stack realizations.
decision: Use architecture/authoring for procedures and docs/kind for readable catalogs; retain Service implementation roots until a second kind is admitted.
status: accepted
tags:
  - stack
  - concern/documentation
  - concern/documentation/adr
---

# Problem
The owner needs quick kind discovery, feature/VP maps with language readiness,
and an ordered contextual backlog, separately from procedures and VP contracts.

# Selected variant
[[#Authoring procedures and per-kind documentation]]

# Searched variants

## Authoring procedures and per-kind documentation

**Selected.**

### Description
Use authoring/ for four architecture-prefixed kind/map/VP creation procedures.
Use docs/{kind}/ for readable maps, task queue/cards and supporting layouts. Only
Service is declared. Keep spec/ and {stack}/ flat until the second-kind admission
moves Service to implementation/service/{spec,stack}. Remove the temporary
migration condition from architecture-kind-create once that transition succeeds.
The owner explicitly chose authoring rather than design to avoid UI-design ambiguity.

Kind/feature-map/VP-map/VP creation procedures are reusable library capabilities even when applied to this repository's catalog. Keep them under library/architecture/authoring and parameterize catalog-specific inputs; skills/ contains only repository-specific placement/configuration extensions, not the authoring procedures themselves.

### Benefits
- Kind discovery and state are separate from normative implementation procedures.
- Language applicability/readiness and task provenance are visible in the kind's docs.
- No large implementation move is needed to document the first kind.

### Costs
- A future coordinated path/consumer migration is required before a second kind.
- The temporary admission instruction needs explicit removal after that migration.

## Flat maps and procedures beside all implementations

### Description
Keep all documentation/procedures flat under the catalog without kind separation.

### Benefits
- Fewer directories initially.

### Costs
- Additional families mix their models/status and reusable procedures are hard to find.

## Move all implementations immediately

### Description
Introduce implementation/service now, before another kind is being admitted.

### Benefits
- The future layout is present immediately.

### Costs
- Broad path changes obscure the documentation review without a second family needing them.
