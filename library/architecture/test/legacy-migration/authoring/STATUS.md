# Stage 2a — authoring disposition review

Base: accepted package revision dc2c4b3e (owner-merged stage 1, PR #355, including #356/#357). Branch/worktree: wp-legacy-migration-step-2a; PR target: wp-legacy-migration. Stage 1's anchor is the accepted execution contract. This stage delivers its required per-skill/per-rule/asset/consumer decisions before stage 2b changes skills.

## Artifacts and invariants

| Artifact | Treatment | Purpose |
|---|---|---|
| REVIEW.md | New | One human review entry point, concrete recommendations, real forks and next bounded slices |
| decisions.json | New curated proposal | Exactly 12 skills and all named rule clauses, owners, disposition reasons and required changes; distinguish proposed base owner from delivered owners |
| assets.json | New curated proposal | Exactly one decision/hash/owner for every tracked design asset, including dynamic templates, canonical references and ADRs |
| check.py and test_check.py | New | Exact source/clause/asset coverage, owner/anchor resolution, no unproved removal, reproducible consumer evidence and negative probes |
| evidence.json, references/consumers shards | New derived evidence | All design-root reference records and source-specific consumer treatment; actual mentions remain distinct from proven active use |
| Existing stage-1 anchor, STATUS and retirement task | Modify | Record owner-merged prerequisites and discoverable stage-2a result; leave task acceptance honest |

Every source remains unchanged. This proposal does not create architecture-base-create, publish a library, alter maps/readiness or remove an old entry/asset. Current diagrams retain their delivered contract. Physical legacy holds are explicit; planned VPs and current Service authoring do not become fictitious replacements for retained families. Stage 2b starts from the package branch only after the owner accepts and merges this stage.

## Decisions log

- G1 — proposed: add a separate base/extension lifecycle authoring procedure; kind admission and selectable-VP delivery have different triggers. Keep generic family bindings; Service startup/registry guarantees stay in the Service base, not the universal procedure.
- G2 — proposed: retain the canonical Service feature reference and accepted path-stability ADR in place during this WP unless a separate superseding decision is accepted. Obsolete creator retirement does not override accepted stable-path constraints.
- G3 — superseded by owner clarification: old Go/.NET/Python implementations are discontinued and will be removed; Angular/Ansible stay outside removal. No backend maintenance profile, old-test relocation or equivalent replacement is required; only actual surviving dependencies need extraction/repair.
- Shared rule mapping uses already-covered, merge, rewrite, retire and retain. Covered rules cause no duplicate prose; obsolete representation fields do not survive merely because a useful intent is retained.
- Stage-8 cleanup must distinguish retained contract checks from execution-only notes/caches. No blanket removal of agent/test folders is inferred.

## Review manifest

| Stage | PR/target | Accepted revision | Result |
|---|---|---|---|
| 1 — execution anchor | PR #355 into wp-legacy-migration, with owner-merged corrections #356/#357 | dc2c4b3e | Accepted prerequisite; source inventory retained |
| 2a — disposition decisions | [PR #359](https://github.com/InsonusK/ai-skills/pull/359) into wp-legacy-migration | Not merged | Checks and fresh-eyes review passed; G1–G3 and concrete clause/asset decisions await owner review |

## Verification

Verified on 2026-12-03:

- Stage-2a check.py passes exact coverage and freshness: 12 skills, 145 named clauses, 122 assets, 961 reference records and 155 consumer/reference files. Source bytes and all old entry/asset paths remain unchanged.
- The parent audit's nine regression tests and this stage's eight negative/round-trip tests pass. They reject missing/stale skills/clauses/assets, dynamic-template loss, nonexistent owners/anchors, duplicate keys and unproved acceptance/removal; consumer serialization preserves every reference, actual catalog bindings and historical-manifest treatment.
- The parent freshness gate passes with 18330 references across its full seven-root scope after adding JSON path discovery. Original stage-1 reference counts remain historical evidence, not silently rewritten claims about that earlier run.
- The local and published stage comparison contains 31 changed paths, all under architecture documentation/verification, within the accepted 150-path budget. Every GitHub file patch is present.
- Backlog, architecture design, link-direction and diff gates pass. Locked Mermaid setup and full test/test.sh pass, including sync of 817 skills. After the final audit-scanner/ledger corrections, both targeted suites and freshness gates were rerun successfully; no runnable delivery changed.
- Separate fresh-eyes architecture and conformance reviews passed. Confirmed findings corrected: production Migration semantics were given their own compatibility policy; the parallel triggers prohibition is an explicit merge rather than falsely claimed baseline coverage; the frozen Mermaid migration manifest is historical; relative JSON canonical-reference bindings are now discovered and explicitly classified. The reviewer independently repeated all 17 tests and both freshness gates with no new issue.

 No runtime source, template, conformance scenario or diagram is changed; runtime builds and graphical rendering do not establish this decision artifact's semantic validity and are outside this stage's change scope. Historical stage-1 verification remains dated in its own record. Full WP acceptance and stage-8 closure remain future work.

## Scope correction after review of PR #359

The owner rejected the backend-maintenance premise and explicitly limited implementation retirement to old Go/.NET/Python. The correction branch wp-legacy-migration-step-2a-review targets the reviewed head, not the package base. The current anchor, registry/cards, parent classifications and authoring/asset/consumer ledgers now use that binding. Old files are not physically deleted in this policy correction; exact deletion slices follow surviving-dependency repair. Earlier validation above describes the original proposal, not current scope acceptance. Correction validation passes: 10 parent audit tests plus 10 authoring tests, both freshness/link gates, backlog/design/link-direction/diff checks and the full repository runner (817 synced skills). Independent review confirmed all 1361 old backend files are implementation-to-retire, with zero Angular/Ansible files in that class. It identified and corrected broad ADR witnesses, stale development/pointer gates and the current TaskBox requirement context. The POSIX ancestor-index portability fix is included. This policy correction performs no implementation deletion.

The backend-only retention policy and broad creator-level asset witnesses from #359 are superseded. Shared Angular assets require a specific applicable clause/template or direct reference, not automatic inheritance of every ADR. The current TaskBox library requirement and Inbox status-key requirement are extracted as current task context, independently of obsolete implementation support.

Published review initially hid three large JSON patches. Asset rows and Go/.NET evidence now use explicitly indexed smaller shards; exact coverage and consumer/source records are rechecked before final publication. No implementation source is deleted by this formatting change.

[Correction PR #360](https://github.com/InsonusK/ai-skills/pull/360) targets the #359 head. Final review scope is 57 changed paths (moves count at both ends), within the 150-path limit; the published comparison exposes every file patch. Stable-address and shard round-trips preserve every decoded unit/file/consumer record and active policy. Both 10-test suites passed after the final serialization change.
