---
name: shared-documentation-contract
description: Own the reusable architecture documentation contract separately from repository placement and creation procedures
problem: Repeating documentation rules in kind/map/VP procedures or storing them in local layout guidance makes catalog state inconsistent and prevents reuse.
decision: One architecture-documentation skill owns the shared documentation contract and its ADRs; creation procedures apply it and repositories bind its paths locally.
status: accepted
tags:
  - stack
  - concern/architecture
  - concern/documentation
  - concern/documentation/adr
---

# Problem
An architecture catalog needs discoverable repository kinds, readable capability/choice maps, explicit implementation readiness and contextual task queues. These requirements apply across repositories, while the choice of a particular catalog root or a one-time implementation move belongs to its repository. Combining both in a local layout ADR hides the reusable contract from other consumers.

# Selected variant
[[#Shared documentation contract with local placement bindings]]

# Searched variants

## Shared documentation contract with local placement bindings

**Selected.**

### Description
The reusable architecture-documentation skill owns the catalog/kind documentation contract: navigation, feature/VP views and their consistency, readiness evidence, task context/order/effort and reference validation. Kind/map/VP creation procedures apply this contract without restating it. The consuming catalog supplies its roots, kinds, implementation locations and languages. Repository-specific placement rules bind those inputs locally and retain their own decisions; no current migration phase or source-specific generator is imposed on other repositories.

### Benefits
- Shared requirements and their rationale travel with the reusable skill.
- The four creation procedures can focus on their independently triggered work.
- Catalogs can apply the contract with different roots and implementation tooling.

### Costs
- Authors load a shared contract alongside the relevant creation procedure.
- Changes to the documentation contract must be propagated to its consuming views and procedures.

## Repeat the contract in each creation procedure

### Description
Define documentation output requirements separately in the kind, feature-map, VP-map and VP creation skills.

### Benefits
- Each procedure carries all of its output requirements in one file.

### Costs
- Readiness semantics, map fields and backlog rules drift across procedures.
- Every shared format change requires several synchronized edits.

## Keep the contract only in repository-local layout guidance

### Description
Describe both documentation semantics and physical placement in the current repository's layout skill.

### Benefits
- One local entry point initially explains the current tree.

### Costs
- Other repositories do not receive the reusable documentation contract.
- Local directory and migration choices are mistaken for shared architecture rules.
