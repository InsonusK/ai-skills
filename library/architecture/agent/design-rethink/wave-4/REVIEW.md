# Wave 4 validation and independent review

## Anchor and scope

The owner accepted the [procedure contracts](../../../authoring/README.md) and [shared documentation contract](../../../authoring/architecture-documentation.skill/architecture-documentation.skill.md) in PR #319. This wave implements four reusable procedures; it does not add a real second kind, change the 37-feature/26-choice Service model or relocate runtime implementations.

## Objective checks

- wave-4/check.py passes: four discoverable procedures, required sections/facets, shared contract application, owned ADRs/examples, relative/root references and anchors; no branch/workspace/task-script details in exported procedures.
- The combined design gate passes: shared layer/client contracts, migrated stack boundary parity, inventory freshness, explicit catalog readiness and new procedures.
- The catalog gate retains 37 features, 26 choices, 35 typed VP relations and 39 example bases; four new owning ADRs bring its active index to 78. No feature/VP readiness is promoted by this wave.
- Full test/test.sh passes, including links, attach/diagram/template checks, conformance copies, tags, 17 backlog cards, ADR ownership and sync of 817 skills to two targets.
- No application source, runtime template or conformance scenario changes; existing application runtime suites were not rerun for this authoring-only stage.

Run from the repository root:

```sh
python3 library/architecture/agent/design-rethink/wave-4/check.py
python3 library/architecture/agent/design-rethink/check.py
bash test/test.sh
```

## Independent contract audit

A separate reviewer checked the four skills against the anchor and skill-design/content/tags/ADR standards. Three confirmed defects were corrected and re-audited:

1. External consumer migration must not retire the shared source instruction before the procedure owner's own catalog completes its transition.
2. Retirement must remove every active instructional mention, including the example, checklist and navigation, while retaining migration history.
3. Shared guarantee changes require impact assessment of all existing realizations; affected unrequested stacks must retain valid evidence or lose their delivered claim without silently expanding implementation scope.

The repeat audit found no remaining substantive defects.

## Independent forward applications

Two independent agents applied instructions to raw tasks before consulting the worked examples, writing only temporary fixture catalogs outside the real repository.

### Capability and VP maps in a foreign catalog

A package family under patterns/, supporting Rust and Python, had common build/compatibility capabilities and variable consumer bindings. The task added optional deterministic-output verification with an OR prerequisite. Outputs retained the baseline, kept one authoritative model and reciprocal feature/VP records, preserved the OR group, and left Python planned despite an existing folder. Supplied Rust readiness was labeled synthetic input evidence rather than a newly executed build. Missing choice cardinality and policy remained explicit questions with task context. Links, endpoints, queue/effort and evidence checks passed without this repository's generator.

### Existing Service admission dry run

A read-only application to the actual Service maps found ExternalDataCache already realized by planned vp-cache-data, with spec and Go/.NET/Python planned. The procedures retained Storage/Cache as a separate unmapped storage capability and rejected duplicate admission. Assertions confirmed the existing feature-level Storage/OutboundSync prerequisites and narrower VP-level DB/API-client prerequisites without silently changing either. Composition/key/expiry/stale policy remained unresolved; a source/maps/layout/task update plan was produced without changing real records.

### Kind admission and spec-only delivery

A second fixture started with a Service kind already under implementation/service/. Admission added an owner-approved schema-package family, derived maps and contextual tasks, then authored only an optional deterministic-output spec with scenarios, owning ADR and concept diagram. Existing Service contents remained unchanged; the guard skipped the already migrated roots. Registry/reference/reciprocity checks passed, and Mermaid parsed the concept. Graphical inspection was unavailable, so the fixture retained spec partial and Python planned rather than overstating verification. No runtime implementation was claimed. The hypothetical flat-root path was checked separately against the corrected transition/removal ownership instruction.

Fixture artifacts are disposable behavioral evidence, not new catalog contracts or permanent fixtures that consumers must install. The runnable gates above validate the actual delivered batch; the task descriptions here permit repeating the forward applications without relying on temporary paths.
