---
name: architecture-kind-create
description: Admit a justified repository architecture family with its own registry entry, maps, implementation roots and backlog
whenToUse: when proposing or adding a new repository architecture kind to a catalog
updated: 20261128
adr:
  - adr/kind-admission-and-layout.md
tags:
  - stack
  - concern/architecture
  - concern/documentation
---

# Goal
- A justified kind boundary with a stable identifier and explicit family baseline.
- A registry entry and navigable kind documentation with feature-map, VP-map and contextual backlog.
- Resolved implementation roots, references and admission checks.

# Core Principle
- **Family boundary** - A new kind changes repository architecture assumptions; a language, transport or optional capability normally varies inside an existing kind.
- **Portable admission** - Use the target catalog binding, with a guarded transitional layout rule recorded in [kind-admission-and-layout](./adr/kind-admission-and-layout.md).

# Rule

## MUST

### Justify the new family
Compare the proposed kind with declared kinds and record why its repository baseline and composition model require a separate architecture family.
- Risk: CLI, a new language or a single optional VP creates a duplicate family and fragments shared architecture.
- Fix: Describe representative consumers, baseline elements, guarantees and differences; keep the proposal undeclared until its boundary and baseline are accepted, and capture unresolved choices as tasks.

### Resolve catalog bindings
Apply [architecture-documentation](../architecture-documentation.skill/architecture-documentation.skill.md) and resolve the kind identifier, documentation root, implementation roots, supported languages and registry format from the target catalog.
- Risk: A consuming catalog inherits paths, scripts or languages that belong only to the skill source repository.
- Fix: Use stable catalog-relative locations and existing conventions, reject identity/path collisions, and distinguish planned delivery roots from actually implemented artifacts.

### Complete the guarded second-kind transition
Apply the [temporary Service layout transition](./references/second-kind-transition.md) only when admitting the second kind into a catalog whose sole Service kind still uses flat spec and stack implementation roots.
- Risk: Adding a family leaves implementation paths ambiguous, or an unrelated catalog is forced through a Service-specific migration.
- Fix: Evaluate the condition from the target registry and paths, complete that migration before registration when it matches, and leave unrelated or already migrated catalogs untouched.

### Build the new family maps
Apply [architecture-feature-map-create](../architecture-feature-map-create.skill/architecture-feature-map-create.skill.md) and [architecture-vp-map-create](../architecture-vp-map-create.skill/architecture-vp-map-create.skill.md) to the new kind baseline.
- Risk: A copied Service map declares capabilities and guarantees the new family does not provide.
- Fix: Derive the new capability model from its requirements and representative layout, reuse existing contracts only where their guarantees fit, and mark planned coverage explicitly without copying another family literally.

### Register a coherent kind entry
Add the kind registry entry and documentation navigation with maps, implementation locations, an ordered contextual backlog and any justified supporting layouts or decisions.
- Risk: The index declares a kind whose readers cannot locate its choices, delivery gaps or follow-up work.
- Fix: Use the shared documentation contract, link shared tasks to one owning card, and distinguish admitted kind documentation from unimplemented VP deliveries.

### Validate admission and existing consumers
Validate the new registry entry, maps, references, layout ownership and affected existing consumers before reporting the kind as admitted.
- Risk: A new kind resolves correctly while the previously supported family stops syncing or building.
- Fix: Run target checks for the changed documentation and implementation paths, compare preexisting guarantees after any relocation, and publish only the readiness supported by results.

# Example
- [Worked application](./examples/admit-family.md) — illustrative inputs, decisions and verification.

# Check list
- [ ] Confirm the accepted family boundary and concrete baseline.
- [ ] Resolve identities, roots and collision checks.
- [ ] Evaluate the temporary migration guard and verify it if applicable.
- [ ] Apply both map procedures and reconcile their outputs.
- [ ] Validate navigation, backlog, declared readiness and affected consumers.
