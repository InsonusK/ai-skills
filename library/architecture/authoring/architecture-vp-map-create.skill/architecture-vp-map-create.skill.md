---
name: architecture-vp-map-create
description: Create or extend a kind VP map with choice contracts, feature coverage, applicability and independent delivery evidence
whenToUse: when creating a kind VP-map, admitting or changing a planned VP, or reconciling its choices, dependencies or realization status
updated: 20261128
adr:
  - adr/choice-and-delivery-state.md
tags:
  - stack
  - concern/architecture
  - concern/documentation
---

# Goal
- A VP-map with stable choices, alternatives, covered features and applicable languages.
- Independent spec and per-language readiness records with evidence or explicit gaps.
- Reconciled dependencies, feature coverage and follow-up task context.

# Core Principle
- **Choices and delivery** - A planned choice remains visible before implementations exist, as [choice-and-delivery-state](./adr/choice-and-delivery-state.md) records.
- **Separate dimensions** - Family applicability, implementation readiness, example ancestry and task execution order answer different questions.

# Rule

## MUST

### Resolve the reviewed capability model
Apply [architecture-documentation](../architecture-documentation.skill/architecture-documentation.skill.md) using the target kind, reviewed feature-map, supported languages and existing VP contracts.
- Risk: Current code packaging replaces the feature model or introduces an unrelated family.
- Fix: Locate authoritative capability and choice records first; when the proposed choice lacks a feature, record the gap and settle feature admission before claiming coverage.

### Admit a real architectural choice
Describe each VP by a stable identity, a selection question, its alternatives or optional presence, constraints and the feature scope it realizes.
- Risk: Every helper or shared layer becomes a nominal VP even though no application-level selection exists.
- Fix: Compare with existing choices, keep foundations visible as foundations, reuse established vp-* identities, and label unapproved proposed identifiers without creating fictitious implementation links.

### Separate applicability from readiness
Record applicable languages independently from the spec and each language realization state.
- Risk: A missing implementation is treated as inapplicable, or one ready stack promotes all stacks.
- Fix: Explain each inapplicable language, preserve planned/partial states where appropriate, and require contract, implementation and check evidence for a delivered claim instead of checking only file existence.

### Derive constraints from normative evidence
Record mandatory, any-of, conditional, exclusion and shared-contract relations from the choice guarantees, keeping example-built-on relations separate.
- Risk: An example using one HTTP base prevents the same VP from being attached to a CLI application that satisfies its actual contract.
- Fix: Name endpoints, group members, activation conditions and evidence; record unresolved constraints as questions and tasks rather than selecting them silently.

### Reconcile choice changes across views
Update the authoritative choice record, reciprocal feature coverage, dependency views, affected layouts and task cards together.
- Risk: The two maps report different capabilities or readiness for the same VP.
- Fix: Regenerate derived views and validate the shared documentation contract; for renames or retirement, repair references and preserve the reason with its owning decision.

# Example
- [Worked application](./examples/record-planned-choice.md) — illustrative inputs, decisions and verification.

# Check list
- [ ] Verify each choice question, alternatives, constraints and stable identity.
- [ ] Resolve feature coverage and mark foundations distinctly.
- [ ] Check applicability independently of spec and stack readiness.
- [ ] Check normative dependencies independently of example lineage.
- [ ] Reconcile both maps, layouts, evidence and task context.
