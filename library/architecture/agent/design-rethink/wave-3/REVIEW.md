# Historical review correction: preserve the Service feature model

PR #321 was closed unmerged at the owner's request. Its reference-preservation
correction is incorporated directly into PR #319 with the kind-scoped
organization recorded in STATUS.md. The branch notes below retain audit history.

Owner direction: restore the existing web-service feature reference's hierarchy,
Common/TestConformance bundle and dependencies, add CLI under InboundSync, and
generalize the family to Service/Application. Do not derive the feature taxonomy
from current VP names or the startup example's implementation completeness.

Worktree/branch: rethink-architecture-design-step-3-review, PR target
rethink-architecture-design-step-3. This is the isolated correction for PR #319.

- Preserve every reference feature and typed relation, including storage choices,
  task criticality, Inbox/Outbox -> TaskBox and Outbox -> outbound dispatch.
- Keep capability classification separate from VP implementation coverage. Missing
  testing/cache realizations remain explicit gaps; they do not remove features.
- CLI adds a synchronous input interface. Interface selection does not itself
  prescribe one-shot/long-running lifecycle; background workers need an execution
  context that remains alive. CLI may enqueue work for a separate worker.
- Health and external-data caching remain catalog-specific extensions; storage
  Cache (Redis/InMemory) and caching external API results are distinct concepts.
- Preserve the existing VP map, ADR index and typed VP relations, adjusting links
  and planned refinements where the approved feature dependencies require it.
- Mechanical checks must retain the reference nodes, common bundle and every
  dependency/group label, and reject losing an any-of group or Outbox prerequisite.

Validation: deterministic generation, reference coverage and negative probes,
links/anchors, Mermaid parser and repository gates; independent fresh-eyes audit.
No executable example or template implementation is changed.

## Result and validation

- The canonical reference now includes CliApi under InboundSync's interface
  choice and retains its old path; an owning accepted ADR records this approved
  generalization and the rejected VP-derived/separate-CLI approaches.
- The rendered feature tree reuses the canonical layout/Common bundle and every
  typed edge. Health and ExternalDataCache are the only catalog-specific additions.
- 37 feature rows are separate from their VP coverage. Testing and Redis/InMemory
  gaps are explicit; the existing current/planned VP matrix remains authoritative.
- All four changed diagrams pass Mermaid's parser. The original catalog checks,
  link/ADR checks and full test/test.sh pass; no runtime sources were changed.
- Eight negative probes reject missing coverage/test members, optional Common,
  lost Outbox/TaskBox prerequisites, a broken NonCritical storage OR group,
  flattened storage choices and each missing mandatory Common root edge.
- Independent read-only review found one checker blind spot (implicit Common root
  edges); the checker now enforces those edges and one consistent decomposition
  parent per feature. Authored hierarchy/status/coverage/lifecycle content had no
  factual findings. The final read-only confirmation found the checker gap resolved and no new issues.
