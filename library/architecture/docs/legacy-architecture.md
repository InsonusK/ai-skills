# Legacy migration review anchor

This is the execution contract for [wp-legacy-migration](service/backlog/README.md#wp-legacy-migration). The owner's clarification on 2026-12-03 supersedes both blanket retention as supported backend deliveries and blanket deletion of the old Go/.NET/Python trees. [PR #359](https://github.com/InsonusK/ai-skills/pull/359) and [PR #360](https://github.com/InsonusK/ai-skills/pull/360) were closed without merging. Accepted stage 1 remains the inventory baseline; its generated policies are comparison leads, not per-solution decisions.

## Цель переноса и удаления

Уточнение владельца от 2026-12-07: новый подход уже находится в `library/architecture`. Из старых каталогов нужно перенести все полезные идеи и решения в этот подход, затем удалить прежние архитектурные описания из `library`.

Для уже реализованных возможностей полезные недостающие требования получают владельцев в текущих скилах. Для ещё не реализованных VP извлекаем самостоятельные [draft-наработки](../draft/README.md): смысл, примеры, ограничения и открытые вопросы, без реализации сейчас. Сырые копии старых скилов и массовые метки `retired` не заменяют этот результат. Обработанный старый источник удаляется после проверки полноты извлечения и зависимостей. Необработанные смешанные материалы — явный остаток работы, а не поддерживаемая legacy-ветка. Конечный результат — удаление старых подходов, а не их бессрочное хранение рядом с новым каталогом.

Согласованная граница текущего WP — старые Go/.NET/Python и общие процедуры ниже. Прежняя отдельная граница Angular/Ansible сохраняется.

## Review one architecture direction across all three stacks

Group old solutions by architectural responsibility across **Go, Python and .NET**, rather than review one stack at a time. Examples of directions are caching, persistence, transactions, outbound clients, HTTP/gRPC entry points, logging, messaging and CLI/packaging. Name the capability boundary before reviewing; neighboring mechanisms need not be put into one oversized group. For every direction identify the corresponding solutions, planning references or explicit absence of a counterpart in each of the three stacks.

Read the source skills, their owned templates/ADRs and relevant executable examples. Compare requirements and behavior with the current `architecture/implementation/service/{spec,stack}` contracts, templates and tests. A similar name, a planned VP or a link count proves no equivalence.

| Finding | Disposition to explain in that group's PR |
|---|---|
| The capability has no current VP realization | Extract useful requirements, decisions and examples into self-contained draft material for the existing future task, then remove the processed old descriptions after dependency checks. Do not copy the obsolete authoring structure or implement the missing VP now. |
| The capability was transferred unchanged | Remove the redundant source after demonstrating coverage and resolving required consumers and owned assets. |
| The capability was reworked and improved | Remove the superseded source after explaining the changed behavior and demonstrating that useful requirements remain covered. |
| A requirement or capability is absent from an existing VP | Identify exactly what was lost, assess its value, and recommend extending the existing VP, adding a separately composable VP, or declining it with a reason. Resolve genuine architectural choices before implementation or deleting their only source. |

A solution may span several rows. Classify its requirements separately rather than hiding a missing feature behind a general replacement label. Preserve useful meaning and decision rationale in the new form; commit provenance identifies the original source without recreating the old catalog as a raw archive. Do not repair an old backend only to keep a catalog scheduled for retirement operational.

Each bounded direction gets one comparison and a separate PR covering all three stacks, explaining **why this disposition, what changes, what was checked, and what remains**. Include source and destination evidence, owned-support treatment and consumer repairs. Do not collect the whole catalog into another global disposition PR. Common requirements, stack-specific differences and the disposition of each source remain explicit; similar direction does not imply identical fate. A missing counterpart is a recorded finding, not a reason to invent a legacy implementation. A bounded group can combine its analysis and resulting change; a genuine fork is reviewed before dependent implementation. Dependent groups start only after the owner merges their prerequisites.

## Preparation document format

Use the [preparation template](../test/legacy-migration/review-template.md) for each direction. The review-facing document starts with three explicit sections, before detailed inventories and test logs:

1. **Old skills and action plan:** exact linked skill names/paths, stack, reviewed scope, proposed action, destination for useful requirements/history and concrete prerequisites. A partial review does not retire the whole skill.
2. **Current skills with overlapping responsibilities:** exact linked names/paths of shared contracts and stack realizations, what each already covers and which old entries it intersects. Identify supporting constraints, planned owners and absent counterparts honestly.
3. **Old decision / current decision / delta conclusion:** one responsibility per row, referring to the two skill lists, with paired examples of calls/settings/output when behavior differs; explain the difference and recommend a specific action and target. Classify unchanged, reworked, missing, old planned-only or obsolete behavior rather than infer equivalence from names.

Every scoped old/current entry participates in the comparison or has an explicit exclusion reason. Distinguish recommendations, owner-accepted decisions and delivered changes. List unresolved choices and removal prerequisites after the comparison, then provide source/ADR/test evidence. A reader must be able to identify the affected skills, existing coverage, behavioral differences and resulting plan without decoding a machine inventory. The [logging preparation](../test/legacy-migration/reviews/logging.md) is the worked example. Preparation approval records dispositions and selected follow-up; it does not silently implement optional features or authorize unrelated source deletion.

## Inventory and scope

| Source root | Files | Skills | Treatment |
|---|---:|---:|---|
| [common-workflow/architecture](../../common-workflow/architecture) | 130 | 15 | Review the groups below; obsolete procedures do not become current authoring guidance merely by moving them |
| [common-workflow/develop](../../common-workflow/develop) | 20 | 7 | Review reusable development rules and client consumers under their existing task cards |
| [Go architecture](../../go/architecture) | 564 | 144 | Per-solution comparison; preserve future-VP work, retire verified redundant sources, investigate gaps |
| [.NET architecture](../../dotnet/architecture) | 767 | 214 | The same per-solution comparison; no blanket maintenance or deletion |
| [Python architecture](../../python/architecture) | 30 | 13 | The same comparison, including unmatched CLI/packaging requirements |
| [Angular architecture](../../angular/architecture) | 1733 | 286 | Outside the owner's Go/.NET/Python retirement scope; keep existing family contracts |
| [Ansible architecture](../../ansible/architecture) | 15 | 1 | Outside that retirement scope; keep existing family contracts |

The reproducible stage-1 inventory covers **3259 files, 680 skill entry points and 720 ownership units**. Each file has an owner and SHA-256; the [machine index](../test/legacy-migration/inventory.json) and [audit tool](../test/legacy-migration/README.md) expose candidate dispositions and local references. No individual removal was approved by that inventory. Detailed reviewed findings take precedence over its generated suggestions; refresh source/consumer evidence when a later PR actually changes those inputs.

## Old common architecture procedures

| Group to inspect | Review question |
|---|---|
| `solution-create`, `solution-update`, `plateau-create-by-solutions`, `plateau-update-by-solutions`, `plateau-component-create`, `solution-plateau-hierarchy` | Their Solution/Plateau authoring approach is obsolete. Inspect potentially useful verification checks, compare them with current owners, and retain only demonstrated missing checks; do not rebuild the old authoring pipeline. |
| `feature-map-create`, `variability-map-create`, `delta-conflict-detection`, `plateau-map-create`, `plateau-map-creation-workflow` | Compare modeling, constraints, conflict and derived-view rules with current authoring skills. Merge only still-useful missing rules; otherwise retire redundant procedures. Inspect canonical feature/VP references, glossary and provenance separately from the obsolete algorithms. |
| `vp-diagrams`, `workflow-consistency-design`, `solution-integration-client-layering`, `solution-taskbox` | Inspect actual current use and remaining value separately. Reuse an existing owner where sufficient; preserve a justified gap or future capability; remove only after evidence and consumer repair. The external TaskBox contract has no fictitious current Service replacement. |

These are review groups, not pre-approved group-wide outcomes or a relocation list. These shared authoring procedures can be reviewed in focused groups of their own; the three-stack grouping applies to implementation solutions. Before any move, state which skills are merged, reworked or removed and why; a mechanical move is justified only for a still-needed independent skill.

## Invariants for every group

1. Preserve the established Service feature model, declared kinds and honest spec/stack readiness. Record future implementation in its owning task rather than silently adding all missing VPs to this migration.
2. Record requirements, source/destination evidence, limitations and a reasoned disposition. Owned references/templates/ADRs and still-required consumers need explicit treatment before deletion; historical references and executable dependencies are different.
3. Keep mechanical moves, semantic changes, test reorganization and ADR normalization independently reviewable. Each PR stays within **150 changed paths**, counting a move as deletion plus addition and including repairs. If a direction is too broad, narrow it by capability or contract while preserving the three-stack comparison; split later implementation stages as necessary rather than start three isolated stack audits. Follow the normal skill-design/content/tags and library-layout rules when changing skills; edit published sources only.
4. Check tracked consumers and selections and state published-path consequences for each actual removal/move. Zero local links does not prove zero external users; unknown external usage does not imply indefinite support of abandoned backend implementations. Resolve that group's cutover in its PR rather than mandate compatibility copies for the whole tree.
5. Run objective checks for the affected artifact; distinguish existing test evidence from missing coverage. Fresh-eyes review checks the source comparison as well as the proposed change.
6. Normalize only confirmed accepted surviving ADRs after the agreed transition. Preserve historical status; do not accept architecture decisions through metadata cleanup.

## Delivery and closure

Stage 1 is merged via [PR #355](https://github.com/InsonusK/ai-skills/pull/355), including its owner-merged corrections. Subsequent work uses the per-group method above, replacing the former global stages 2a/2b and whole-tree preservation proposals. The [cache direction](../test/legacy-migration/reviews/cache.md) is accepted through #361/#362. The [application-logging comparison](../test/legacy-migration/reviews/logging.md) is accepted through #363, including #366/#369; its required event-registry preservation/transfer remains unimplemented. The [concurrency comparison](../test/legacy-migration/reviews/concurrency.md) is accepted through #370; its scoped source follow-up remains pending. At the owner’s request, execute already accepted groups before starting more comparisons. The corrected first execution extracts cache ideas into [draft design input](../draft/service/cache/README.md) and deletes the reviewed standalone source plus cache-only descriptions. Mixed descriptions still await their own extraction/removal; the initial archive-only version of #371 is not the accepted result. The [stage manifest and decisions log](../test/legacy-migration/STATUS.md) record acceptance and checks. The WP remains open.

Existing cards retain responsibility for [development migration](service/backlog/develop-guidance-migration.md), [Go route guidance](service/backlog/go-api-route-guidance.md), [client retirement](service/backlog/legacy-client-skills.md), [surviving .NET test locations](service/backlog/legacy-dotnet-test-location.md) and [ADR normalization](service/backlog/normalize-adr-status.md). Re-evaluate the need for old-runtime repairs against each group's reference/retirement outcome; none of those cards requires modernizing a retired implementation just to delete it later.

### 8 — close the workpackage

After the agreed groups are accepted, remove files needed only during execution: temporary scripts, scratch inventories, intermediate plans/logs and execution caches. Classify remaining consumers first. Retain or rehome permanent validators/fixtures, normative assets, useful source-review findings for future VPs and minimal acceptance evidence; a preservation record must remain discoverable from its future task. Run final verification before discarding temporary tools, repair links/selections/runner references, and check the cleaned tree again.

Update actual task statuses and outcomes, the package section and queue/completed tables in the backlog, the package registry where required, and the final stage manifest. Record checked revision, stage/aggregate PRs and acceptance outcome. Mark the WP Completed only when its agreed criteria are met and the owner accepts the result. The owner performs all merges, including the final package PR into develop.

## Evidence limits

The scanner covers tracked local source/config/template references, names and ancestor sync selections. Name mentions are investigation leads; neither these nor structural checks establish behavioral equivalence. Generated copies and audit artifacts are excluded as independent consumers. Remote master content and other repositories' selections were not inventoried. The stage-1 snapshots remain historical evidence until affected source/consumer inputs change; they do not certify every solution as supported, preserved or replaceable.
