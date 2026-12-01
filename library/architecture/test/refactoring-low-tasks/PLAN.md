# Three bounded refactoring tasks

## Review contract

Base: rethink-architecture-design at 74fabb38. Task branch: architecture-low-backlog. This document applies the three existing backlog cards; it does not authorize runtime development, another repository kind, legacy retirement or final package acceptance.

1. Every one of the 12 planned VP records and external-ID stack delivery has exactly one contextual task owner. TestConformance and its children, Common coverage and cache-storage gaps receive explicit dispositions. New future packages have bounded capabilities, prerequisites, requested spec/stack scope, completion/merge criteria and checks. OR and conditional dependencies remain OR/conditional. Planning never promotes readiness, establishes a final planned-* skill name, or approves an open contract.
2. Move only Service implementation roots: spec, go, dotnet and python become implementation/service/{same-root}. Keep identifiers, contents and runtime behavior; repair consumers, relative links, registry, sync, scripts, manifests, attach/conformance/template bindings and diagrams. kinds.json still declares only Service. Retire the temporary second-kind-transition reference and its active instructions; amend the active admission ADR and repository-local layout rule to the permanent per-kind layout. Preserve the migration history in the existing task card.
3. Catalog verification belongs under library/architecture/test, with a README linked from the catalog. Inventory every artifact under agent and every verification artifact under docs before relocation. Separate mixed content: requirements stay in owning contracts, architectural decisions in owning ADRs, procedures in authoring, future work in backlog, verification in test. Historical reports retain their original evidence dates and limitations; new runs are recorded separately. Application tests shipped in VP examples/templates stay with those deliverables.
4. All active links and execution entry points resolve after both moves. Generated reports write to test. No historical run is relabeled as a newly passing check. Retained non-verification tools have an explicit purpose and destination in the inventory.

## Batches and artifacts

One implementation stage uses architecture-low-backlog-step-1, with a PR into architecture-low-backlog. The three tasks are ordered waves within that stage, each checked, audited and committed separately. This keeps the coupled path changes executable together without requiring interim owner merges. The owner performs all merges.

| Batch | Classification and deliverables | Gate | Status |
|---|---|---|---|
| Preparation | New: this anchor, before-inventory and a repeatable preparation check | Inventory coverage and baseline intent assertions | Approved by owner; preparation checked |
| Task context | New: bounded packages/cards and intent ownership; modify: backlog registry/index and context checks | Each delivery intent has one owner; card/index/dependency/evidence checks; separate audit; commit | Checked, audited, committed (8daaac34) |
| Service roots | Move: four implementation trees with reference repairs; modify: all consumers and permanent layout instructions; remove: temporary transition reference | Reference/sync checks, attach/template/conformance checks and affected runtime checks; separate audit; commit | Checked, audited, committed (ec67930c) |
| Test separation | Classify/split/move: all inventoried verification support and reports; modify: consumers, entry points and task outcomes; new: test README | Before/after inventory coverage, relocated checks and behavioral tests, repository checks; separate audit; commit | Completed; checked and separately audited |

## Inventory and validation

[before-inventory.json](before-inventory.json) lists the exact 64 agent artifacts, proposed dispositions, the two explicitly identified documentation reports, and tracked implementation counts. These dispositions are reviewed against file contents during the separation stage; mixed files must be split rather than blindly moved. Repository test wrappers are consumers, not automatically relocated merely because they invoke catalog checks. Additional verification artifacts found during the content audit must be added to the inventory.

Run `python3 library/architecture/test/refactoring-low-tasks/check.py` for the preparation checkpoint. Delivery stages extend that checkpoint to validate ownership, migration coverage, references and final destinations. Run the existing backlog and catalog checks per stage, then supported relocated behavioral and repository checks. Run affected example/build checks when moved paths affect delivery. Record commands, failures/skips and environment limitations in a separate report; do not treat a green structural check as runtime proof.

## Decisions log

- 2026-12-01: Keep the three requested task scopes unchanged; final wp-refactoring acceptance remains a separate task.
- 2026-12-01: Keep this harness in the final test root from the start to avoid moving the migration evidence itself.
- 2026-12-01: Treat propagation, migration and formatting utilities as authoring/maintenance tools, not catalog tests; verify their actual role before retaining them outside test.
- 2026-12-01: No architectural forks identified in the agreed destinations. Unresolved future VP semantics remain explicit questions in their delivery cards.

## Preparation evidence

The preparation check verifies 12 planned records plus external-ID stack work, inventories every tracked agent artifact exactly once, and checks all four implementation-root counts against the baseline. The original preparation checkpoint was inventory evidence only. Delivery results and limitations are now recorded in [RESULTS.md](RESULTS.md); the final migration gate also checks destinations, readiness, links and source preservation.

- 2026-12-01: Owner approved the anchor and requested continuation. Combine the three coupled tasks into one implementation stage with separate wave commits; do not merge any branch to advance the next wave.

- 2026-12-01: Keep roadmap-source.md as explanatory provenance under docs/service rather than a test report: the model cites its capability/choice origins, and it contains no verification run.
- 2026-12-01: Keep ten asset-writing utilities under agent with explicit purposes; namespace migrate.py is primarily a verification entry point and moves to test with its optional --write mode.
- 2026-12-01: Correct two stale historical check assumptions uncovered by running all relocated gates: imported Mermaid labels and service namespace placeholders. No application contract/source changes.

- 2026-12-01: Keep the history-based migration proof outside the permanent repository entry point; it requires the original baseline commit, while normal checks must work in shallow CI checkouts.
