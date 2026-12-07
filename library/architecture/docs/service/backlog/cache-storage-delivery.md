# Select and deliver cache storage

Status: Deferred

Workpackage: [wp-cache-storage](README.md#wp-cache-storage)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the retained Cache, Redis and InMemory feature nodes have no current VP mapping; Storage is only partially covered by persistent DB VPs. This card owns delivery planning; the catalog model remains the sole readiness source. Creating this card does not approve unresolved contracts or deliver runtime code.

## Sources and scope

- [Catalog model](../catalog.json)
- [VP choices/readiness](../vp-map.md)
- [Feature coverage and dependencies](../feature-map.md)

Requested release scope: Shared admission/spec and explicitly selected Redis/InMemory realizations for Go/.NET/Python; unselected variants remain planned. The owner confirms the selected release before delivery; any narrower release must explicitly retain the omitted stack/variant work here.

## Dependencies and start condition

After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation.

First decide cache-store admission and selection contracts for Redis OR InMemory; do not invent a selectable VP for grouping nodes. Then deliver only the accepted variants. Persistent and Cache may coexist; neither is a mandatory substitute for the other. This is separate from caching external API results.

## Expected result

Resolve the named selection questions first, record accepted decisions in the owning skill, then deliver only the selected contract and stack scope with attach bindings, templates and executable examples. Preserve the existing layer/composition guarantees. This task completes when every selected artifact is verified, omitted work has an explicit retained disposition, and readiness is updated only with reviewed evidence. Its bounded package is reviewed into develop after its declared dependencies merge; the owner performs the merge.

## Validation

Run backlog ownership/link checks, model/view checks, reference/sync and affected attach/template/conformance checks. Run the selected stacks' executable examples, including applicable failure, cancellation and transaction boundaries; record unsupported combinations and skips explicitly. Verify dependency alternatives/conditions and declared readiness against the chosen release. A spec-only or partial delivery cannot claim all requested stack implementations passed.

## Open decisions

Cache guarantees, eviction/TTL, lifetime and whether one or several VPs own these variants need acceptance. Choose concrete stack/variant release scope before implementation. Stable names for planned-* records are not selected here. The owner selects release scope; investigate and settle these choices before dependent implementation.

## Reviewed legacy input

The [cross-stack cache review](../../../test/legacy-migration/reviews/cache.md) preserves the old Go Redis adapter, typed port/miss contract, serialization/key prefix and integration example, plus .NET's planned typed-port/engine/loss-tolerance rationale, as future-design input. Python has no old cache counterpart in its architecture catalog. It records missing TTL policy, error-boundary inconsistencies and partial test coverage. Use or explicitly decline those inputs during this delivery; they are not a current cache implementation or a requirement to maintain the old runtime. External-result caching has a separate owner below.

Полезные требования и идеи Go/.NET извлечены в [draft-наработки кеширования](../../../draft/service/cache/storage.md). Материал описывает поведение, границы текущего подхода, ограничения прежнего решения и открытые вопросы без зависимости от старых скилов. Реализация VP сейчас не выполняется. При будущей работе использовать либо явно отклонить эти идеи, а затем убрать ненужный draft.
