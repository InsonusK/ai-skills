# Revisit the variation-point attach rule

Status: Needs decision

Workpackage: [wp-composition](README.md#wp-composition)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md)

## Context

The allow-list check makes changes to a VP's base explicit. Its earlier interpretation encouraged unnatural .NET database structure merely to avoid editing base files. The owner questioned that rule on 2026-11-07. The current interim rule permits natural base edits when listed in attach.allow; preserve that behavior while evaluating the replacement.

## Sources and scope

- [Catalog Layout and interim rule](../../../README.md)
- [Extension contract and ADRs](../../../implementation/service/spec/base-plateau-extension.skill)
- [Current attach gate](library/architecture/test/check-vp-attach.sh)
- [Entities integration invariants](../../../test/dotnet-entities/INVARIANTS.md)

All three stack catalogs and their attach.allow files are in scope. Inspect shared-file intersections between VPs before proposing a rule. No redesign of the entities model or repository contracts belongs to this task.

## Dependencies and start condition

This belongs to wp-composition after the refactoring package merges to develop. Its proposal decision or implementation does not block wp-refactoring.

Start with a bounded investigation before the next VP edits a shared method. Coordinate with [middleware selection](middleware-selection.md) if its proposed registration changes the same extension contract.

## Expected result

1. Inventory actual shared edits and distinguish edits that commute from those whose execution order is part of the application's semantics.
2. Present the owner with concrete examples and trade-offs: retain explicit allow-lists, introduce stage methods, use stage metadata, or another justified option. Stage methods/attributes are proposals, not an approved design.
3. After the choice is agreed, record the owning ADR and update the spec, stack guidance, examples, allow-lists and check consistently.
4. Keep unintended edits detectable; do not pass by disabling the gate or inventing infrastructure solely to avoid an ordinary base edit.

## Validation

Run the attach gate and shared checks from the execution guide. Prove that an unlisted base edit fails, an explicitly allowed natural edit passes, and each approved ordered composition executes in the declared order. Run tests for all examples whose registration or runtime behavior changes.

## Open decisions

Owner approval is required for the replacement rule, how it models ordering, and the extent of any migration. Investigation can begin without that choice; implementation of the replacement cannot.

## Investigation (2026-11-15)

[Decision brief](../../../test/attach-rule/REVIEW.md) and its reproducible inventory cover all 39 allow files across the three stacks. The recommendation is to keep the explicit file gate, permit natural edits and describe shared-edit semantics using the existing visible order/dependency mechanisms. Mandatory stage methods and metadata dispatch are compared as alternatives. No replacement is approved or implemented; this card remains `Needs decision` until the owner chooses the rule and migration scope. Validation evidence and the proposal are in the brief; the implementation PR must add the owning ADR once the choice is agreed.

## Recommendation (unaccepted proposal)


Retain explicit `attach.allow` declarations as the file-change gate, permit natural edits to the owning code, and describe the meaning of shared edits separately from their permission. Keep execution order explicit in the existing composition root and middleware lists. Introduce a stage method only for a demonstrated lifecycle responsibility; do not require a method or metadata registration for every VP.

This is option B below. It addresses the conflict that motivated the task without replacing the already ordered middleware contract. File permission alone cannot establish composability, and a startup stage system would not solve changes to entity mapping or command registries.


## Options for the owner (unaccepted proposal)


| Option | Concrete effect | Benefits | Costs |
|---|---|---|---|
| A. Keep allow-lists and the interim rule only | Continue listing `ItemConfiguration.cs`, roots and registries as changed; explain each edit in PR prose | No runtime or metadata migration; detects undeclared file changes | Shared semantics remain distributed across PRs; contradictory spec prose still needs correction |
| B. Allow-lists plus a composition explanation (recommended) | For a shared edit, state its owning element, semantic operation, prerequisite and any required relative order; reference existing ordered lists or constructor dependencies | Natural structure; review distinguishes independent edits, ordered logic and alternative sample implementations; existing gate retained | Requires review of semantics; an explanation is not a mechanical proof of compatibility |
| C. Mandatory stage methods | Split roots into explicitly invoked setup/start/stop methods and place VP calls there | Useful where a real lifecycle needs a named phase; invocation order is visible | Does not address shared domain/registry edits; forces small methods for unrelated edits; still needs resource/error handling and explicit middleware order |
| D. Stage metadata with a dispatcher | Register stage/order attributes in .NET and equivalent metadata in Go/Python, discover and invoke stages | Can validate stage names and missing/duplicate registrations | New common contract and three dispatchers; ties/cycles/dependencies/cancellation/disposal need rules and tests; order becomes less visible; still does not solve mapping edits |

For B, a concrete review entry would read: “`NewHandlers`: add `CompleteItem` beside `ImportItems`; their registration order is immaterial; build decorated `AddItem` before `ImportItems`; pass the same middleware list to all handlers.” For the .NET root: “insert `UnitOfWork` inside `StoreFailures`, so commit failure is translated before logging; resolve both within the command scope.” These are proposals for review content, not a new manifest syntax.

The [middleware-selection task](library/architecture/docs/service/backlog/middleware-selection.md) remains separate: any future construction-time filtering must preserve these relative orders and nested dispatch. Do not choose its metadata API as a side effect of the attach rule.


## Proposed migration after agreement (unaccepted proposal)


1. Record the approved choice in an ADR under the owning extension spec and reconcile the shared spec with the catalog interim rule.
2. Review all three stack extension skills, inherited examples, templates, `attach.allow` and `conformance.copy`; keep independent VP settings and optional-to-optional neutral contracts. Change only those affected by the agreed contract, without redesigning entities/repositories.
3. Retain the negative file gate; add agreed ordering/combined-composition scenarios and run affected examples on their supported runtimes. For B, demonstrate the merged Go/Python `CompleteItem` + `ImportItems` registries and .NET failure translation around UoW, rather than claiming file permission proves those combinations.

No replacement, new manifest syntax, stage API or catalog-wide migration has been implemented. The task remains `Needs decision`; approving this research PR alone does not mark the architecture choice approved.
