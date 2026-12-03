# wp-legacy-migration — review record


## Current method — owner clarification, 2026-12-03

The owner requires substantive review of each old solution/skill or small coherent group in a separate PR. Preserve useful work for capabilities not yet implemented; remove verified unchanged/improved replacements; investigate missing requirements before deciding whether to extend a VP, add a composable VP or decline the behavior. Preserved work is reference, not a supported legacy backend. Old Solution/Plateau authoring procedures are obsolete; inspect useful checks, compare feature/VP modeling guidance, and assess other helpers' actual use. The [anchor](../../docs/legacy-architecture.md) now records this method; it supersedes the global 2a/2b and whole-tree retention proposals below. The package remains open, including closure step 8.

PRs #359 and #360 were closed without merging because their blanket treatment contradicted this scope. They are rejected proposals, not prerequisites or accepted evidence. New focused branch `wp-legacy-migration-go-cache-review` starts from the owner-merged package at `dc2c4b3e57574b9a37a80d94fac656cb1c00df43`.

### First focused group — Go cache

| Exact changed path | Treatment / review purpose |
|---|---|
| `library/architecture/docs/legacy-architecture.md` | Replace superseded blanket proposals with the owner's per-group method; retain scope and closure gates |
| `library/architecture/test/legacy-migration/reviews/go-cache.md` | New source-backed review of one eight-file solution and relevant example behavior; preserve input for two future cache tasks |
| `library/architecture/docs/service/backlog/cache-storage-delivery.md` | Link preserved storage input to its future owner |
| `library/architecture/docs/service/backlog/cache-data-delivery.md` | Link preserved cache-aside behavior and composition questions to its future owner |
| `library/architecture/docs/service/backlog/legacy-architecture-retirement.md` | Replace the global authoring-decision prerequisite with per-group review requirements |
| `library/architecture/docs/service/backlog/README.md` | Expose the ongoing review method in the existing WP queue |
| `library/architecture/test/legacy-migration/STATUS.md` | Current method, decisions, checks and stage acceptance record |

Scope: seven documentation paths, within the 150-path limit; no old source, template, example, current VP or readiness change. The source/consumer inventory stays unchanged because the new report is audit evidence, excluded from executable-consumer discovery. The two task backlinks point to that evidence, not to legacy skills.

Decisions:

- D10 (owner direction): Retire the blanket keep/delete approaches. Per-group findings and useful source preservation replace F1/F2's universal compatibility/support proposals; apply cutover analysis only to actual moves/removals. Angular/Ansible stay outside Go/.NET/Python retirement.
- D11: Preserve the Go cache solution unchanged as reference: cache storage has no mapped VP and external-data cache remains planned. Route adapter/contract input to cache storage and cache-aside behavior to external-data cache. Do not repair its old runtime or infer that its entire plateau/dependencies have been reviewed.
- D12: Record source inconsistencies and missing coverage explicitly rather than import old claims as proven guarantees. Current construction/interface/layer owners already cover general structural responsibilities.
- F4 (existing future-task fork): Cache composition and storage admission/variant selection remain with the two existing cache tasks. This PR adopts no attachment API and changes no current VP.

Verification on 2026-12-03: `audit.py` passes with the unchanged 3259 source hashes and 17667-reference snapshot; all nine `test_audit.py` tests pass. Backlog, architecture design/model, library-link direction and diff checks pass. The existing example passes all 11 domain-service scenarios (50 steps), using `-count=1` with Go 1.26.11; Redis itself is not exercised. The existing report-link checker also passes when run with `SUMMARY` set to the new focused review, validating every source/task link there. Separate fresh-eyes review checked all eight sources and the selected example against current contracts; one overstrong miss-wording claim was corrected, with no remaining findings. The reviewer independently passed report links/anchors, snapshot freshness, backlog/diff checks and the example's domain scenarios using `-mod=readonly`. Detailed runtime/coverage limits are in the [focused review](reviews/go-cache.md). [PR #361](https://github.com/InsonusK/ai-skills/pull/361) publishes this seven-path group; the GitHub comparison exposes all seven patches without omissions. Preservation acceptance and merge remain with the owner.

## Historical stage-1 record

## Scope and artifact plan

Base: develop at `4e7d63a3`, after owner acceptance of wp-refactoring and the three corrective packages. Package branch: `wp-legacy-migration`. Stage branch/worktree: `wp-legacy-migration-step-1`. The [anchor](../../docs/legacy-architecture.md) is proposed for review; no bulk migration has started.

| Artifact | Treatment | Purpose |
|---|---|---|
| docs/legacy-architecture.md | New | Short execution contract, retained scope, proposed destinations, invariants and real forks |
| test/legacy-migration/audit.py | Copy and modify | Recover scanner from closed PR #326 (`5d843e32`); use current registry paths, development map and stronger integrity checks |
| development-map.json | New | Curated source/destination/gate record for every old development skill |
| inventory.json, ordered path-table and root shards | New derived evidence | Exact source hashes, ownership, dispositions, consumers, reference fingerprint; expanded queries remain available |
| README.md, test_audit.py, STATUS.md | New | Invocation, regression verification, evidence and review manifest |
| docs/README.md, test/README.md, retirement task and queue | Modify | Discoverable audit and accurate remaining decision state |
| Old source trees, current runtime deliveries and generated skills | Retain unchanged | Stage 1 has no migration/removal/behavior change |

All artifacts above belong to stage 1. Later stages are proposed in the anchor; their exact path lists, classification (copy/move, semantic repair, metadata or removal), dependency closure and <=150-path budget must be recorded in a stage manifest before implementation. Stage branches target the package branch; the owner merges them. No aggregate PR to develop is ready until the agreed package scope is complete.

## Decisions log

- D1: Include all six actual legacy architecture roots plus common-workflow/develop; no family or support asset is omitted because it lacks a Service counterpart.
- D2: Recreate the paused audit in architecture/test, preserving PR/commit provenance, rather than revive its old refactoring branch or historical report paths.
- D3: Use existing kind registry paths for candidate discovery. Similar names and planned rows remain comparison leads, never replacement proof.
- D4: Keep full source/ownership/consumer-set evidence in small shared-table/root snapshots; rebuild detailed reference records with count/fingerprint verification and expanded queries. This avoids a 25,000-line generated reference dump dominating review. Published comparison initially omitted two large JSON patches; path tables and large-root file rows are now chunked into reviewable files.
- D5: Record old Go route prose and logging-level guidance as semantic work before any move that would perpetuate conflicts. The vp-diagrams/treeView reconciliation is already delivered.
- D6: Keep task cards as requirement owners; do not reopen the three completed corrective packages or advance ADR normalization before its transition gate.
- D7 (owner review, 2026-12-03): Replace automatic old-authoring relocation with an explicit stage 2a for per-skill/per-rule merge, rewrite, remove or retain decisions. The anchor contains an initial comparison of all 12 old design skills; the old Solution/Plateau creation pipeline is not the current Service standard. Implementation in 2b waits for accepted dispositions, owned-asset treatment and consumer/cutover evidence.
- D8 (owner review, 2026-12-03): Split former steps 4 and 5 into independently reviewable Go-route, logging, client-consumer and retained .NET test-layout work; make steps 6 and 7 explicit removal and ADR-metadata operations under their existing cards.
- D9 (owner request, 2026-12-03): Add explicit stage 8 for WP closure: remove execution-only files, preserve permanent contracts/checks and minimal acceptance evidence, then update actual task/package statuses and backlog; Completed requires fulfilled criteria and owner acceptance.
- F1 (owner review): Published-path compatibility and the first cutover policy; recommend a staged window without duplicate skill identities.
- F2 (owner review): Retained scope and proposed authoring/development owners; recommend retaining unmatched families and backend/CLI contracts rather than adding future VP delivery to this package.
- F3 (owner review): Surviving server-owned Go consumers and any logging semantic change; preserve adopted current route/test behavior.

## Review manifest

| Stage | PR / target | Merged revision | Checked scope | Result |
|---|---|---|---|---|
| 1 — audit and anchor | [PR #355](https://github.com/InsonusK/ai-skills/pull/355) into wp-legacy-migration, including [#356](https://github.com/InsonusK/ai-skills/pull/356) / [#357](https://github.com/InsonusK/ai-skills/pull/357) | `dc2c4b3e57574b9a37a80d94fac656cb1c00df43` | Seven source roots; no source changes or removals | Owner merged; execution method subsequently clarified above |
| Go cache — preserve future work | [PR #361](https://github.com/InsonusK/ai-skills/pull/361) into wp-legacy-migration | Not merged | Seven documentation paths listed above; eight-file solution unchanged | Validated and independently reviewed; preservation disposition awaits owner acceptance |

## Review correction — 2026-12-03

Branch/worktree: `wp-legacy-migration-step-1-review`, based on the reviewed PR #355 head `d1e0bb28`; [correction PR #356](https://github.com/InsonusK/ai-skills/pull/356) targets `wp-legacy-migration-step-1`. The published correction comparison contains all 10 changed paths with no omitted file patches. The owner requested semantic classification before old-authoring migration and clarification of former steps 4–7. The anchor, retirement task and generated authoring policies are aligned with that request; no skill source or runnable delivery changes. Earlier 2026-12-02 results below remain historical evidence, not a claim that the revised review diff was tested then.

Correction checks: the audit freshness/link gate and all nine scanner tests pass; backlog and architecture design gates pass; a source/ownership/consumer comparison confirms identical source bytes, owned-file records, consumer sets and full reference fingerprint. The initial comparison covers exactly all 12 old design skills once. Separate fresh-eyes review found no blocking issue and independently passed the nine tests plus freshness/link gate. Its note that old maps already allow planned chosen realizations is now explicit in the preliminary comparison. The corrected per-skill table is a proposal for stage 2a, not approval of individual removals or adoption of new authoring procedures.

## Closure-plan addition — 2026-12-03

The owner merged correction PR #356 into the stage-1 head. This addition uses `wp-legacy-migration-step-1-review-closeout` from that updated head (`9d3d211a`) and targets `wp-legacy-migration-step-1`. It adds stage 8 and cleanup/status/backlog acceptance details only; WP execution and completion remain pending. Checks: report freshness/link validation, backlog consistency and diff checks pass; separate fresh-eyes review found no issues. The addition changes two documentation files only.

## Verification

Verified on 2026-12-02:

- `python3 library/architecture/test/legacy-migration/audit.py` passes: seven roots, 3259 assets, 680 skill entry points, 720 ownership units and 17667 reference records; snapshot freshness and report links/anchors pass; no removal is eligible.
- `python3 library/architecture/test/legacy-migration/test_audit.py` passes all nine tests. Coverage includes missing/duplicate assets, invalid owners/dispositions, unproved removal, nonexistent replacements/consumers, source hashes/root coverage, current kind-registry candidate discovery, lossless ownership/consumer serialization, link-dependency failure, name-only and relative/wiki/import consumers, quoted/commented ancestor YAML selections and history ownership.
- `python3 library/architecture/test/check-architecture-backlog.py` and `python3 library/architecture/test/design-rethink/check.py` pass: 40 cards, 37 features, 26 choices, current views and authoring/layout checks remain consistent.
- Locked Mermaid setup and full `bash test/test.sh` pass, including all repository gates and sync of 817 skills to two targets. After the last scanner-only corrections, the nine audit tests and default audit gate were repeated successfully; the independent reviewer repeated them as well. Temporary dependency/sync outputs are ignored worktree artifacts.
- The required separate fresh-eyes audit found an old layering contract incorrectly labeled as a replacement candidate and missing quoted/commented ancestor YAML selection support. Both were corrected with regression coverage; the reviewer confirmed the fixes with no new findings.
- The complete stage scope is 33 changed paths, all under architecture documentation/verification, within the 150-path budget. `git diff --check` passes. The published GitHub comparison exposes all 33 file patches with none omitted; path/root chunking is covered by size and exact-coverage assertions. The independent reviewer additionally verified a complete round-trip of all 3259 file records and 720 unit records after chunking. No old source, runtime example, template, conformance scenario or generated skill is changed.

Runtime builds are not required for this audit because delivered code/templates/scenarios are unchanged; no behavioral replacement is claimed. External repository selections and remote master content remain unknown, as recorded in the anchor. Full package acceptance, bulk migration, removals and ADR normalization remain pending owner review and later separately merged stages.
