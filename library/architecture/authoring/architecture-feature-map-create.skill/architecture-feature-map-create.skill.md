---
name: architecture-feature-map-create
description: Create or extend a repository family capability map with typed dependencies, VP coverage and language status
whenToUse: when creating a kind feature-map, admitting or changing a feature, or reconciling its dependencies and VP coverage
updated: 20261128
adr:
  - adr/capability-model-before-coverage.md
tags:
  - stack
  - concern/architecture
  - concern/documentation
---

# Goal
- A reviewed capability model with stable feature identities and baseline/variable classification.
- A feature-map with dependencies, realizing VPs, language coverage and explicit gaps.
- Updated authoritative records, derived views and validation evidence.

# Core Principle
- **Capability baseline** - Requirements and a concrete family member explain capabilities; current skill filenames only provide implementation evidence.
- **Model continuity** - Preserve a reviewed family model when adding a capability, as [capability-model-before-coverage](./adr/capability-model-before-coverage.md) records.

# Rule

## MUST

### Resolve the family and documentation contract
Apply [architecture-documentation](../architecture-documentation.skill/architecture-documentation.skill.md) to the target kind and identify its reviewed feature reference, concrete baseline and supported languages.
- Risk: A map reconstructed from implementation files loses unimplemented requirements and silently changes the family.
- Fix: Read the kind registry, requirements, existing maps and a representative layout; when no reviewed baseline exists, propose one from intended behavior and explicitly record assumptions.

### Admit capabilities with stable identities
Give each new or changed feature a stable name, user-visible purpose, scope and traceable requirement before assigning its implementations.
- Risk: One row per class, transport helper or test scenario turns a capability model into a file inventory.
- Fix: Compare the proposed capability with existing features, retain useful hierarchy and identities, and record renames or retirement explicitly instead of duplicating a capability under another name.

### Classify from the family baseline
Classify features as common or variable from the intended family guarantees and a concrete baseline, preserving reviewed classifications unless a justified decision changes them.
- Risk: An absent VP implementation makes a required capability seem optional or removes it entirely.
- Fix: Explain the baseline behavior and its owned elements; model alternatives below their capability, distinguish structural foundations from selectable choices, and retain common features with incomplete coverage.

### Type hierarchy and prerequisite relations
Record decomposition groups and cross-feature prerequisites separately, retaining their direction, cardinality, condition and evidence.
- Risk: An OR group becomes several mandatory prerequisites, or a decomposition parent is mistaken for an execution dependency.
- Fix: Use the target vocabulary for mandatory/optional/all-of/any-of/exactly-one relationships and for requires, grouped requires-any and exclusions; do not use an untyped tree for a dependency graph or infer prerequisites from filenames.

### Reconcile coverage without inventing realizations
Bind each feature to the VP or foundation that realizes its stated scope and derive coverage only from reviewed applicability and readiness evidence.
- Risk: Linking one partial VP to a broad capability makes all of that capability appear delivered on every language.
- Fix: Identify the covered part, retain partial or unmapped gaps and inapplicable languages, reconcile reciprocal VP records, and queue missing contracts without fabricating skill paths.

### Propagate the admitted change
Update the authoritative model and every affected map, dependency view, layout, decision reference and contextual task before validating the change.
- Risk: The feature is visible in one map while its consumers, ownership or delivery state disagree elsewhere.
- Fix: Use the target regeneration mechanism when present, check the shared documentation contract, and compare the change against the reviewed reference to catch lost features or dependency groups.

# Example
- [Worked application](./examples/add-capability.md) — illustrative inputs, decisions and verification.

# Check list
- [ ] Resolve inputs and documentation ownership.
- [ ] Check stable identities, purpose and reviewed baseline classification.
- [ ] Verify typed groups, prerequisite conditions and evidence.
- [ ] Verify reciprocal VP coverage and explicit per-language gaps.
- [ ] Regenerate affected views and pass shared documentation checks.
