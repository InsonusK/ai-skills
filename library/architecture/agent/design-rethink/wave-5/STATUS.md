# Stage 5: legacy architecture audit and retirement plan

## Anchor

The owner merged PR #323 and authorized the next task, explicitly assigning Markdown prose wrapping to another agent. The existing [retirement task](../../../docs/service/backlog/legacy-architecture-retirement.md) governs this audit: inventory all old roots, classify every asset, identify replacement/consumer gaps, then migrate before retirement. [The review page](../../../docs/legacy-architecture.md) is the human anchor; inventory.json is derived evidence, not a second architecture model.

## Artifacts and invariants

| Artifact | Classification | Acceptance |
|---|---|---|
| audit.py and inventory.json | New | All tracked old assets, owners, candidate destinations and tracked incoming consumers accounted for; deterministic freshness check |
| docs/legacy-architecture.md | New | Compact family/guarantee gaps and ordered migration batches, with real unresolved decisions visible |
| Existing retirement card and queue | Modify | Audit result and remaining migration work honest; Markdown task untouched |
| Independent family/service audit | New evidence | Neither planned VPs nor similar names are accepted as replacement proof |

- Preserve the 37-feature Service model and all current declared-kind/readiness facts.
- Do not register Angular/Ansible or any other second kind merely to empty old directories.
- Treat replacement paths as candidates, not equivalent or verified deliveries.
- Keep active published contracts and their owned support/history intact until compatibility, replacement and consumer checks pass.
- Search tracked links, imports, source/config/template paths, bare-name mentions and directory sync selections; preserve the distinction between historical mentions and active consumers.
- State that external selections and remote master contents are unknown; zero local links do not authorize deletion.
- The updated mermaid-diagram contract requires treeView-beta with config for directory diagrams; record the conflicting old vp-diagrams instruction as a migration blocker, without reformatting unrelated sources in this audit.

## Decisions log

- Inventory all six actual old roots, including Angular and Ansible; narrowing to backend languages would omit active published contracts.
- Use four disposition classes; retained-reference includes actively retained contracts and identifies them as such, while implementation-to-replace means a candidate requiring proof, not an already superseded delivery.
- Keep this stage to the complete audit/transition plan because full removal is blocked by concrete missing guarantees and the published-path compatibility decision.
- Proposed: migrate shared procedures first with stable identities and repaired consumers, then compare backend/CLI guarantees, then remove only proven redundant deliveries.
- Unresolved: ownership of non-Service families, external-path compatibility window, normative home of cross-system consistency design, and handling of non-equivalent identity/CLI contracts.

## Progress

The audit is implemented on rethink-architecture-design-step-5, based on merged PR #323. Exported skills, runtime deliveries and implementation roots remain unchanged. The overall retirement task remains open until actual migrations and compatibility checks finish; completing this audit does not unblock ADR-status normalization.

## Validation and independent review

The final inventory gate passes: six legacy roots, 3234 tracked assets, 673 skill entry points, 712 ownership units and 17381 target/source/line reference records. Compact path-indexed serialization preserves all records while reducing repeated strings; --unit and --consumers provide expanded queries. Historical/name-only mentions are not treated as proof of runtime dependency or external use.

Independent audits of the shared/backend and Angular/Ansible/Python families confirmed the replacement gaps recorded in the review page. A separate scanner/plan audit found two defects, both corrected and rechecked: internal legacy name-only consumers were omitted, and candidate discovery initially missed stack-suffixed realizations. Behavioral assertions now confirm a concrete Angular name-only consumer, Go gRPC spec/stack discovery and local directory-selection expansion.

Six in-memory invalid-inventory probes were rejected: missing asset, duplicate asset, unknown owner, unproved removal claim, nonexistent replacement candidate and nonexistent consumer source. Inventory freshness passes. New documentation links/anchors and all 17 task-card/index states pass. The combined design gate and full test/test.sh pass, including sync of 817 skills. No old contract, runtime example, template, scenario or diagram was changed, so runtime suites and diagram parsing were not rerun.

The audit is complete for the isolated stage PR. Actual migration/retirement remains subject to the concrete ownership/compatibility decisions and missing replacement proof; this stage does not mark the retirement task Completed. The Markdown wrapping card and its queue row remain unchanged because another agent owns that task.
