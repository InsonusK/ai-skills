# Wave 3: feature/VP maps and decision navigation

> Historical migration/review record. Preserve its original evidence dates and scope; current requirements belong to the owning skills, catalog model and backlog. Relocation does not rerun or certify its historical checks.


Parent: rethink-architecture-design after owner merge of PR #316. Stage branch: rethink-architecture-design-step-3, PR target rethink-architecture-design. The updated work-in-git-tree workflow supersedes reuse of the old waves worktree. Future review fixes use a review branch into this stage branch; the owner merges.

## Contract and artifacts

The reviewed parent [invariants](../INVARIANTS.md) govern this wave. Human docs only: no new VP implementation or legacy-catalog migration.

- catalog.json: source for reference-derived feature classification, independent VP coverage, VP questions/choices, planned status, typed dependencies, evidence and open questions. Existing skills/ADRs remain authoritative for implementation and architecture decisions.
- feature-map.md: common baseline grounded in real package/project paths, optional features, application types and current/planned coverage; no feature per test file.
- vp-map.md: every current spec plus every planned capability, independent of whether a stack realization exists. Proposed identifiers are marked explicitly.
- vp-dependencies.md and Mermaid diagrams: requires, grouped requires-any, shares-contract, unresolved and separately derived example-built-on relations.
- roadmap.md: single current/planned status view replacing the README's duplicate roadmap tables; links back to actual realizations and backlog decisions.
- decisions.md: derived index of all current spec/stack ADRs and relevant shared layer/client ADRs, retaining owners and declared status without promoting stack choices into universal rules. Superseded ADRs are reached through replacements.
- catalog.md / README: navigation and explanation; generation and validation tool in this wave directory checks coverage, graph endpoints, evidence, references, generated-view freshness and hard-dependency cycles.

## Decisions log

- Preserve the parent roadmap once as a frozen evidence snapshot, so source anchors remain checkable in shallow clones; it is not a current status view.
- Use a small JSON model plus deterministic generated views; there is one status owner, not independently edited roadmap tables in README and the maps.
- Baseline classification describes the actual startup-only family member; health is conditional for long-running services, not mandatory for a one-shot CLI.
- Keep existing vp-* identifiers; unnamed broker/TaskBox/Inbox/Outbox proposals use descriptive planned-* keys, explicitly not newly approved VP names.
- Do not infer dependencies from skill links, stack examples or shared readiness. Record attach.allow lineage separately and keep any OR requirement grouped.
- Current HTTP proto-mode Scope explicitly requires co-hosted gRPC. Record a conditional requires edge for that mode plus separate shared-contract evidence; correct the earlier sample's overbroad independence claim, without applying the condition to the OpenAPI-only HTTP mode.
- Cache composition, broker roadmap gaps, queue transaction integration and other unspecified planned constraints stay open. This wave does not settle them.

## Progress

Maps and checks are complete and prepared for an isolated stage PR; the owner performs the merge. Wave 4 authoring procedures remain outside this stage.

## Validation and audit

- The original 31-row VP-derived feature draft is superseded by the review correction: 37 reference/catalog-extension features retain the Service model, with implementation gaps in feature-map.md; see [REVIEW.md](./REVIEW.md).
- 26 choice records cover 14 current contracts (12 VPs and two foundations) plus 12 planned capabilities; external ID is spec-only, not marked implemented.
- 35 VP-level typed relations retain grouped OR, conditional table/API-mode constraints and the reference-level planned Inbox/Outbox/TaskBox prerequisites; 46 feature-level relations separately retain hierarchy, alternatives and Requires. 39 example bases are discovered from attach*.allow, separately from product prerequisites. Conditional selection cycles are not build-order cycles.
- The active decision index has 57 architecture-owned ADRs (17 spec, Go 5, .NET 20, Python 15) plus 15 shared-layer/client/.NET-layer records and the feature-reference owner decision (73 indexed records). Undeclared ADR status remains undeclared; archives are reached only through replacements.
- catalog.py validates source coverage, actual baseline paths, applicability tags, graph endpoints, OR groups, unconditional cycles, evidence anchors, ADR registration, example bases, links and deterministic generated-view freshness. It needs Python stdlib only and no remote access or historical git objects.
- Four deliberate invalid-model probes were rejected: unknown target, broken requires-any group, omitted current spec and unconditional prerequisite cycle.
- All four new .mmd files pass Mermaid's parser (temporary Mermaid/jsdom tooling under /tmp/rethink-wave3-mermaid, outside the repository).
- Repository test/test.sh passes, including link direction, attach manifests, template parity, 923 C# identities/references, conformance copies, scenario vocabulary, backlog/ADR checks, the new catalog gate, and aism sync of 812 skills. Runtime examples were not rerun because this stage changes no executable application source, template or conformance scenario.

```sh
python3 library/architecture/test/design-rethink/wave-3/catalog.py --write
python3 library/architecture/test/design-rethink/wave-3/catalog.py
python3 library/architecture/test/design-rethink/check.py
bash test/test.sh
```

The independent read-only audit found two issues: omission of the accepted pending Go notification-dispatch decision, and unconditional HTTP/proto sharing. Both were corrected in the source model/evidence and regenerated views. The final review confirms coverage and relation semantics, with no outstanding findings. No unresolved queue/cache/broker/model-ownership policy was decided in this wave.

## Kind-scoped organization after owner clarification

The owner explicitly authorized further work directly in PR #319 and closing #321 unmerged. The corrected Service reference/CLI semantics are reused; #321 is closed. This permission supersedes a separate review branch for this change.

Current organization: authoring/ owns the four agreed procedure contracts; docs/README.md and kinds.json declare Service as the sole kind. docs/service owns feature-map (including VP/language coverage), VP-map (including explicit applicability/spec/stack status), task queue/cards and supporting details/layouts. Coverage is included directly in feature-map.md; the redundant coverage redirect was removed. The roadmap compatibility page has no independent status table. Implementation directories remain flat. The new cards cover documentation, authoring skills, legacy architecture inventory/retirement and the second-kind path transition. That transition removes its temporary kind-create condition after successful validation, as requested.

This PR's review checkpoint is the readable kind documentation and task queue; the four actual authoring skills are a queued follow-up once that shape is accepted. The proposed work order is explicit and does not block independent Ready tasks behind Deferred items. No future agent-team kind is declared.

Readiness is recorded explicitly with applicability/evidence; file presence only checks a recorded claim. Registry paths drive source discovery. A second-kind registry is rejected while implementations remain flat. The source-ref and Common/test/cache coverage preservation gates remain in place.

Final organization checks: test/test.sh passes with 15 Service task cards, registry-driven model discovery, explicit readiness tests, 37 preserved features, 26 VP/foundation/planned choice records, 35 VP relations, 39 example bases and 73 active library decision records. All four Service diagrams parse. Negative probes confirm that existing files do not promote planned status, missing assets cannot support an implemented claim, and a second kind cannot retain flat roots. The independent audit confirmed the registry fixes with no remaining factual/path findings. No executable example source/template/scenario changed in this stage.

The shared architecture-documentation skill now owns the reusable documentation contract and its accepted ADR. The local library-layout ADR is narrowed to the repository binding, retaining history in git; shared rules do not inherit current paths or migration state. Authoring/Service entry points and the four-procedure backlog apply the common contract. The index now includes 74 library ADRs, inventory 79 consumers and sync 813 skills. Shared-skill structure/links/ADR checks, full repository checks and independent portability/ownership review pass. Local references remain plain skill names under the separate-source-root rule; no prohibited cross-root link was added.
