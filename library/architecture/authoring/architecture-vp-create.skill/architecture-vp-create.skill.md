---
name: architecture-vp-create
description: Create or extend a VP delivery with a normative spec, selected stack realizations, conformance evidence and reconciled catalog state
whenToUse: when writing a new VP spec, adding a stack realization to an existing VP, or changing its delivered guarantees and integration contract
updated: 20261128
adr:
  - adr/scoped-verifiable-delivery.md
tags:
  - stack
  - concern/architecture
  - concern/documentation
---

# Goal
- A normative VP spec or reviewed extension of its guarantees.
- Requested stack realizations with explicit ownership, integration contracts and runnable evidence.
- Updated maps, layouts, dependencies and readiness matching the delivered scope.

# Core Principle
- **Guarantees before code** - The spec owns behavior shared by realizations; stack skills make that contract executable for their own ecosystem.
- **Scoped delivery** - Deliver spec-only or selected stacks without claiming unsupported variants, as [scoped-verifiable-delivery](./adr/scoped-verifiable-delivery.md) records.

# Rule

## MUST

### Resolve the admitted choice and delivery scope
Apply [architecture-documentation](../architecture-documentation.skill/architecture-documentation.skill.md) and identify the target kind, VP choice, covered feature scope, required guarantees and requested delivery languages.
- Risk: Writing code silently admits a new capability or assigns unrequested stacks a completed status.
- Fix: Read the maps, relevant foundation/layer contracts and existing dependencies; settle missing choice identity or feature scope before implementing it, and distinguish spec-only work from stack delivery.

### Apply skill and decision standards
Apply [skill-design](library/design/skill-design.skill/skill-design.skill.md), [adr-create](library/design/adr-create.skill/adr-create.skill.md) and, when a second differing stack exists or is planned, [skill-stack-split](library/design/skill-stack-split.skill/skill-stack-split.skill.md) to delivered skills.
- Risk: A catalog procedure grows a conflicting format or makes the generic spec load every stack.
- Fix: Use the target implementation roots and established identities, keep common guarantees in the spec, let each extension link its spec, and record decisions with the owning contract rather than a task log.

### Specify observable guarantees
Define selection scope, preconditions, behavior, settings, technical and domain outcomes, cancellation/lifecycle and testable invariants at the level of the VP contract.
- Risk: A skill is a file list with no way to decide whether an implementation conforms.
- Fix: Apply the existing layer contracts, separate supported modes from unresolved cases, state defaults and failure semantics, and mark settings or outcomes as inapplicable with a reason where the VP introduces none.

### Define ownership and composition boundaries
State the added elements, extension points, permitted changes to existing elements, prerequisite choices and path ownership for each supported integration mode.
- Risk: Two VPs overwrite the same file or an example base becomes a mandatory architectural dependency.
- Fix: Compare with the target family base and other affected VPs, keep true prerequisites conditional or grouped when required, document shared-element composition, and record unresolved conflicts before claiming attachability.

### Deliver implementation code in its proper form
Apply [skill-code-delivery](library/design/skill-code-delivery.skill/skill-code-delivery.skill.md) to each delivered code unit and make stack instructions parameterize application-owned names and paths.
- Risk: An agent copies example-specific entities or rewrites fixed support code from prose.
- Fix: Ship runnable fixed support as scripts/assets or an existing library, declare identifier-only template substitutions, show how each delivered file is used, and keep illustrative examples separate from generic Fix instructions.

### Exercise the shared contract on every delivered stack
Define shared observable conformance scenarios in the spec and run them unchanged with stack-specific steps in each requested realization.
- Risk: One language weakens a guarantee while still presenting the same VP as implemented.
- Fix: Use the target conformance-copy mechanism when available, keep genuinely stack-only scenarios separate, and run the affected example build, tests, attach and template checks; a spec-only delivery records scenarios without claiming unexecuted stack conformance.

### Draw and verify the two levels
Apply [vp-diagrams](library/common-workflow/architecture/design/vp-diagrams.skill.md) to the concept and each delivered example flow using the target spec and stack roots.
- Risk: Concepts depend on a particular language or example diagrams name files that do not exist.
- Fix: Use the resolved implementation locations instead of assuming flat roots, name roles in the concept and actual files in example flows, parse changed diagrams and inspect their rendering.

### Reassess existing realizations when guarantees change
Assess every existing realization against changed shared guarantees and retain a delivered claim only with still-valid evidence.
- Risk: updating the spec and one requested stack leaves other stacks marked implemented against a contract they no longer satisfy.
- Fix: identify affected scenarios, integration boundaries and previously published guarantees; revalidate affected realizations or mark them partial/planned with follow-up context, without implementing unrequested stacks, and leave unrelated verified deliveries unchanged.

### Publish only verified delivery state
Update the authoritative VP record, reciprocal feature coverage, dependencies, aggregate layouts and backlog from the completed contract and check evidence.
- Risk: Creating a skill file marks all applicable languages ready or hides incompatible file placement.
- Fix: Check shared documentation consistency and layout collisions, retain planned/partial states for undelivered work, and report commands/results and any remaining limitations with the delivery.

# Example
- [Worked application](./examples/deliver-selected-stack.md) — illustrative inputs, decisions and verification.

# Check list
- [ ] Resolve the admitted choice, required guarantees and requested scope.
- [ ] Apply skill, ADR and applicable stack-split standards.
- [ ] Specify behavior, settings/outcomes and composition ownership.
- [ ] Classify code delivery and distinguish illustrations from application instructions.
- [ ] Run shared scenarios and stack checks for every delivered realization.
- [ ] Validate concept/example diagrams and affected layout ownership.
- [ ] Reassess affected existing realizations after shared guarantee changes.
- [ ] Reconcile documentation and record readiness from evidence.
