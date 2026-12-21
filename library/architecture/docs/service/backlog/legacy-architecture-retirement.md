# Audit and retire the old architecture catalogs

Status: Needs decision

Workpackage: [wp-legacy-migration](README.md#wp-legacy-migration)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner is replacing old Go/.NET/Python architecture implementations with the current VP catalog. Review related solutions by architectural direction across Go, Python and .NET: preserve useful work for future VPs, retire verified transferred/improved replacements, and investigate missing requirements before deciding their owner. Preserved source is reference, not continued legacy-runtime support. Review common architecture procedures by the same focused method; Angular/Ansible are outside this backend retirement scope.

## Sources and scope

- [Old common architecture](../../../../common-workflow/architecture)
- [Old Go architecture](../../../../go/architecture)
- [Old .NET architecture](../../../../dotnet/architecture)
- [Old Python architecture](../../../../python/architecture)
- [Focused client retirement](legacy-client-skills.md)

## Dependencies and start condition

Start only after [wp-refactoring](README.md#wp-refactoring) is accepted and merged into develop; respect this gate for inventory, compatibility investigation and migration as well as deletion.

After current-catalog acceptance, agree the retained contracts and replacement plan before migration. Required consumers without replacements block removal. The prepared audit in PR #326 is paused context, not a completed retirement or permission to resume before this gate. Resume or recreate that audit on the legacy package branch from develop; do not merge it into the refactoring branch.

## Expected result

Use the accepted inventory of library/common-workflow/architecture and every library/{stack}/architecture to review one architectural direction at a time across Go, Python and .NET, each in a separate PR with clear reasons, requirement comparisons, changes and checks. Identify the source or absence of a counterpart for every stack, compare common and stack-specific requirements, and record a separate disposition for each source. Read owned templates/ADRs and relevant example behavior as well as entry skills. Preserve not-yet-reimplemented useful work with a future VP/task owner. Remove proven unchanged or improved replacements after consumer/support treatment. For absent requirements in existing VPs, assess value and decide extension, composable VP or reasoned rejection before deleting their only source. Reuse the established Service feature model and keep readiness honest. Update links, selections and sync inputs for actual changes; do not blanket retain or delete a backend tree.

## Validation

Search tracked links/config/templates and consumer selections, validate all replacements and sync, and execute tests for changed runnable deliveries. The inventory must account for every old item and unresolved consumer.

## Open decisions

Exact destinations and retirement timing depend on the inventory. Common foundational guidance may survive under a new owner. Coordinate the narrower client and test-location retirement tasks rather than duplicating them.

## Resumed audit — stage 1

The start gate is satisfied on develop. The [migration anchor](../../legacy-architecture.md) refreshes closed PR #326 on the independent wp-legacy-migration package branch and includes all six architecture roots plus the coordinated development-source inventory. The [stage record and manifest](../../../test/legacy-migration/STATUS.md) identify evidence and remaining decisions. At stage 1 no old source was moved or removed; subsequent execution is recorded below. The package and this task remain open. The owner merged stage 1 in PR #355, including #356/#357; the later clarification in the anchor governs focused execution. Each group resolves its own source preservation, consumer and cutover consequences before dependent changes.

## Authoring review before migration

The old Solution/Plateau authoring approach is obsolete; inspect it for useful missing verification checks. Compare feature/VP modeling procedures with current authoring owners before deciding whether to merge or retire them. Assess other helpers by actual use and remaining value. Each skill or coherent group gets its own PR, including owned reference/history assets and consumer treatment. No blanket move into architecture/authoring or catalog-wide disposition PR is authorized.

## Focused review in progress

The owner accepted the [cross-stack cache review](../../../test/legacy-migration/reviews/cache.md) through #361/#362 as the first bounded group. It compares Go's implementation, .NET's planned choices and Python's absence of a counterpart; preserves useful input for the existing cache tasks; and records source/coverage limits. It changes no old implementation or current VP. This task and the WP remain open.

The accepted [application-logging review](../../../test/legacy-migration/reviews/logging.md) compares the three stacks and shared policy, distinguishes reworked guarantees from useful control differences, and records recommendations plus consumer/removal prerequisites. The existing development-migration card owns policy/control disposition; no old backend maintenance or new runtime capability is added here.

The owner accepted logging preparation through #363/#369, including #366's named event-registry requirement. Required registry transfer before source deletion remains pending; accepting the comparison does not deliver it.

The accepted [cross-stack concurrency preparation](../../../test/legacy-migration/reviews/concurrency.md) compares ordinary row versions with the old .NET checks of several related records and ETag/If-Match templates. This card retains those useful requirements and their limitations until a scoped project/API consumer justifies a current-skill extension or separate capability. The comparison proposes no old-runtime repair, source removal or new VP release. The remaining identity/persistence responsibilities of partially reviewed skills still need their own direction reviews.

## Выполнение уже принятых групп

Цель, подтверждённая владельцем 2026-12-07: извлечь из прежних архитектурных описаний все полезные идеи в новый подход, затем удалить старые описания из `library`. Для ещё не реализованных VP сохранять самостоятельные наработки в `library/architecture/draft/`, не тратя сейчас время на реализацию. Сырые архивы и массовые пометки `retired` не являются выполнением переноса.

Первая группа — [кеширование](../../../draft/service/cache/README.md): полезное из Go и плана .NET передано двум существующим cache-задачам. Удаляются восемь файлов самостоятельного Go-решения и девять чисто cache-описаний в structure трёх plateau. Все они имеют получателей в draft. Необработанные смешанные описания и копии кода ещё существуют; их остаток перечислен в карте переноса. Всё `go/architecture` этим шагом не удалено.

Временный архивный вариант #371 исправляется отдельным review-PR; 16 сырых снимков удаляются, массовые предупреждения снимаются, зависимости/ссылки исправляются по факту удаления. Текущие реализации и готовность VP сохраняются. Далее — перенос реестра событий и остальные уже рассмотренные группы, затем следующие ограниченные сравнения. Полное удаление прежних каталогов остаётся результатом WP после обработки всех их полезных наработок.
