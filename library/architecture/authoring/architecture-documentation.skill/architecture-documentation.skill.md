---
name: architecture-documentation
description: Maintain a readable architecture catalog with kind discovery, feature and VP maps, explicit implementation readiness and an ordered contextual backlog
whenToUse: when creating, reviewing or updating documentation of an architecture catalog, including its kind index, feature/VP maps, language readiness or backlog
updated: 20261202
adr:
  - adr/shared-documentation-contract.md
tags:
  - stack
  - concern/architecture
  - concern/documentation
---

# Goal
- A catalog index identifying declared repository kinds and linking their documentation.
- Per-kind feature and VP maps with consistent relationships, applicability, explicit readiness and evidence.
- An ordered task index with contextual task cards and effort estimates.
- Reachable supporting references and passing consistency/link checks.

# Core Principle
- **Shared documentation contract** - Creation procedures apply one documentation contract instead of independently defining its outputs, as [shared-documentation-contract](./adr/shared-documentation-contract.md) records.
- **Capabilities and delivery** - A feature describes an intended capability; a VP describes a choice that realizes it; implementation evidence does not define the feature taxonomy.
- **Single state owner** - Present both navigation directions while maintaining one authoritative set of relationships and readiness facts.

# Scope
A kind identifies a repository architecture family; languages and input transports are dimensions within a kind. The target catalog root, documentation root, declared kinds, implementation locations and supported languages are inputs; this contract does not assume this library's directory tree, scripts, source format or current migration stage.

# Rule

## MUST

### Locate the target catalog and its owners
Record the supplied catalog/documentation roots and the owners of authoring procedures, human documentation and normative VP deliveries before changing their contents.
- Violation: assuming every consuming repository contains `library/architecture` or this repository's validation scripts.
- Risk: a reusable procedure edits nonexistent paths or copies a source library's local setup into another catalog.
- Fix: resolve paths from the target's own registry/configuration and use catalog-relative links; keep reusable rules separate from repository-specific placement and migration instructions.

### Make declared kinds discoverable
Provide a catalog README and documentation index that identify each declared kind, its purpose and links to its maps, backlog and implementation locations.
- Violation: listing a possible future family as if its kind and contracts already exist.
- Risk: readers cannot tell which architectural families they can actually select.
- Fix: separate declared kinds from future directions and give each declared kind a stable identifier and a documentation entry point.

### Keep a short entry point for each kind
Give each kind a README linking its feature-map, VP-map and ordered backlog, with supporting layouts, dependency details and decision references reachable as needed.
- Risk: readers must reconstruct a family from scattered status, coverage and implementation pages.
- Fix: put the main questions in the two maps and task index; use supporting pages for detail without creating competing current-state tables.

### Describe capabilities and their coverage in the feature map
Show each admitted current/planned feature's meaning, common/variable classification, typed dependencies, realizing VPs and coverage for every applicable language in the kind's feature-map.
- Violation: removing an unimplemented capability or replacing an established capability hierarchy with a list of VP filenames.
- Risk: implementation gaps disappear and architectural choices lose their intended guarantees.
- Fix: preserve the family's reviewed capability model and dependency groups, explicitly showing partial or unmapped coverage; explain aggregate coverage so a partial catalog does not imply that every configured application is incomplete.

### Describe choices and readiness in the VP map
Show each planned/current VP's question, alternatives or optional presence, covered features, constraints, applicable languages and independent spec/per-language readiness in the kind's VP-map.
- Violation: treating a planned realization as inapplicable, or treating an example's selected transport as a universal prerequisite.
- Risk: legitimate choices are excluded or readers assume an unavailable implementation is ready.
- Fix: distinguish applicability from delivery state, mark unspecified realization identifiers and missing implementations explicitly, and separate normative dependencies from example lineage.

### Preserve dependency meaning and scope
Record relation type, direction, any-of group, condition and supporting evidence for every architectural dependency, following [mermaid-diagram](library/design/mermaid-diagram.skill/mermaid-diagram.skill.md) when drawing it.
- Violation: flattening an alternative/OR group into mandatory edges or presenting contextual selection rules as unconditional build order.
- Risk: valid compositions are rejected or unsupported combinations appear valid.
- Fix: retain the reviewed grouping and prerequisite semantics, state which mode/table/context activates a condition, and leave unconfirmed relations visibly unresolved.

### Record readiness from reviewed delivery evidence
Maintain explicit spec and language readiness with references to the accepted contract, implementation and appropriate checks, preserving one authoritative source for every fact.
- Violation: setting implemented because a file exists or synchronizing stale duplicate status tables independently.
- Risk: skeletons and incomplete variants appear complete while the two maps disagree.
- Fix: validate recorded claims against their evidence, preserve planned/partial/unmapped distinctions and update all derived views together; keep ADR decision status separate from implementation readiness.

### Keep an ordered backlog with recoverable context
Maintain each kind's proposed execution order and task cards with status, effort, origin/context, sources/scope, dependencies/start condition, expected result, validation and open decisions.
- Risk: an agent cannot restore the reason for a task, select suitable reasoning capability or determine whether work is ready.
- Fix: keep one task owner and link cross-kind work rather than duplicating cards; allow independent Ready work below Deferred items, and distinguish task priority from feature dependencies.

### Use the agreed effort scale
Assign every queued/completed task an effort of `low`, `medium` or `high` according to the capability and reasoning required.
- Risk: file count or priority is mistaken for difficulty, causing unsuitable task assignment.
- Fix: use `low` for bounded execution under settled requirements and architecture, including coding, diagnosis, migration and tests; use `medium` when architectural judgment, incomplete contracts or difficult implementation reasoning need a strong general-purpose agent at medium reasoning effort, and `high` for that agent with reasoning above medium when interacting architectural choices demand it; revise or split the estimate if new decisions emerge rather than rating by task length, language count or validation volume.

### Keep records owned and references valid
Link architecture decisions to their owning skills, preserve superseded records through their replacements, and keep catalog navigation independent of the source repository's internal task history.
- Violation: storing a shared documentation decision only in a repository-local layout skill or turning stack-specific decisions into universal rules.
- Risk: other catalogs cannot obtain the contract, or readers follow historical/local constraints as current shared policy.
- Fix: keep shared documentation-policy ADRs with the changed reusable contract, repository-specific binding ADRs with their local owners, and implementation ADRs with the VP/layer that owns them.

### Validate documentation changes before marking them complete
Check kind registration, reciprocal feature/VP mappings, applicability/readiness consistency, dependency endpoints/groups/conditions, task/index correspondence, references and freshness of derived views after each change.
- Risk: mechanically consistent-looking pages hide missing features, contradictory state or broken navigation.
- Fix: run the target catalog's objective checks and parse changed diagrams, inspect rendering for structural changes, require the affected runtime checks when delivered implementation changes, and state any unverified claim without inventing evidence.

# Check list
- [ ] Paths and ownership follow [Locate the target catalog and its owners](#locate-the-target-catalog-and-its-owners).
- [ ] The catalog and kind entry points make maps, backlog and implementations discoverable.
- [ ] Both maps follow their capability/choice rules and reflect the same relationships.
- [ ] Dependency groups, conditions and unresolved relations retain their meaning.
- [ ] Readiness has reviewed evidence and an authoritative owner.
- [ ] Tasks have recoverable context, readiness, proposed order and a valid effort estimate.
- [ ] Decisions stay with their owners and historical records are not current recommendations.
- [ ] Documentation checks and applicable implementation checks have passed, with limitations stated.
