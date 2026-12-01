# Wave 4: reusable architecture authoring procedures

> Historical migration/review record. Preserve its original evidence dates and scope; current requirements belong to the owning skills, catalog model and backlog. Relocation does not rerun or certify its historical checks.


## Review contract

The owner merged PR #319 and authorized this stage. The reviewed [procedure contracts](../../../authoring/README.md), [shared documentation contract](../../../authoring/architecture-documentation.skill/architecture-documentation.skill.md) and [parent invariants](../INVARIANTS.md) are the anchor; this stage implements their four procedures without changing the capability model or moving implementation roots.

## Artifacts and acceptance

| Artifact | Classification | Acceptance |
|---|---|---|
| Four authoring skills and their own ADRs/examples | New | Independent triggers, portable inputs, shared output contract, no local task history |
| Authoring README and task state | Modify | Procedures discoverable; accepted documentation and delivered procedures reflected in queue |
| wave-4/check.py | New | Structure, links/anchors, ADR ownership, procedure coverage and no source-only dependencies |
| Worked applications and independent audit | New evidence | Existing Service updates and a foreign-root catalog exercise the procedures without creating a real second kind |

## Invariants

- Preserve the reviewed feature model and Common/Variable classification independently of delivered VPs.
- Keep spec and per-stack readiness independent of applicability and file existence.
- Use the target catalog's roots and checks; no exported procedure requires this repository's scripts, branch names or task queue.
- Keep the second-kind migration as one guarded temporary instruction; remove it after the migration succeeds.
- Keep illustrative names and paths out of generic Fix instructions; do not require every stack or a new dependency for every VP.
- Apply skill-design/content/tags, ADR, stack-split, diagram and code-delivery standards where their artifacts require them.
- Preserve one owner for each relation/readiness fact and update affected derived views/layouts together.
- Keep new prose on semantic lines; the separate wrapping cleanup is outside this wave.

## Decisions log

- Implement the four scopes already approved in PR #319 rather than reopening the catalog organization.
- Use prose-only worked examples, not a second schema or generator consumers must install.
- Apply the common documentation contract from each procedure; link another creation procedure only when it is a required sub-step.
- Keep readiness honest for spec-only delivery and selected stacks; do not fabricate unrequested implementations.

## Progress

The four procedures, their ADRs/examples and the validation gate are complete on rethink-architecture-design-step-4, based on merged PR #319. [Validation and independent review](REVIEW.md) records passing checks and corrected findings. The owner reviews and merges the stage PR; no runtime application code is changed.

## Final decisions and hand-off

- Shared-spec changes reassess existing realization claims even when implementation scope is one stack.
- Consumer migrations do not retire the shared temporary instruction; the procedure owner does so after its own catalog transition, removing every active instructional mention.
- Documentation acceptance is complete in PR #319; authoring delivery is complete for stage review. Markdown wrapping cleanup and legacy-catalog inventory/retirement remain separate queued work.
