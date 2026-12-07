# External data cache

Status: Deferred

Workpackage: [wp-external-data-cache](README.md#wp-external-data-cache)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the retained `vp-cache-data` delivery intent in the catalog model and its evidence. The catalog records this choice as planned, with unresolved semantics retained below. This card owns delivery planning; the catalog model remains the sole readiness source. Creating this card does not approve unresolved contracts or deliver runtime code.

## Sources and scope

- [Catalog model](../catalog.json)
- [VP choices/readiness](../vp-map.md)
- [Feature coverage and dependencies](../feature-map.md)
- [Origin evidence](../roadmap-source.md#status)

Requested release scope: Shared spec plus Go/.NET/Python realizations. The owner confirms the selected release before delivery; any narrower release must explicitly retain the omitted stack/variant work here.

## Dependencies and start condition

After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation.

Requires database capability AND supported API client capability, without selecting a mandatory engine/transport here. Resolve the old wrapper-service conflict with the current no-service-to-service contract before implementation. Method eligibility, TTL and stale-answer policy remain application decisions. This is distinct from Redis/InMemory cache storage.

## Expected result

Resolve the named selection questions first, record accepted decisions in the owning skill, then deliver only the selected contract and stack scope with attach bindings, templates and executable examples. Preserve the existing layer/composition guarantees. This task completes when every selected artifact is verified, omitted work has an explicit retained disposition, and readiness is updated only with reviewed evidence. Its bounded package is reviewed into develop after its declared dependencies merge; the owner performs the merge.

## Validation

Run backlog ownership/link checks, model/view checks, reference/sync and affected attach/template/conformance checks. Run the selected stacks' executable examples, including applicable failure, cancellation and transaction boundaries; record unsupported combinations and skips explicitly. Verify dependency alternatives/conditions and declared readiness against the chosen release. A spec-only or partial delivery cannot claim all requested stack implementations passed.

## Open decisions

Composition, key/expiry defaults and stale-data behavior remain unresolved. Stable names for planned-* records are not selected here. The owner selects release scope; investigate and settle these choices before dependent implementation.

## Reviewed legacy input

The [cross-stack cache review](../../../test/legacy-migration/reviews/cache.md) compares all three stacks and preserves Go's old cache-aside hit/miss flow, optional-cache failure policy and representative scenarios as future-design input. The .NET cache variants were only planned; Python has no old cache counterpart. Go's old topology is not directly compatible with current layer/attach rules; cache failures and expiration lack executable coverage. Evaluate those behaviors and composition alternatives here, separately from cache-store realization. This reference neither selects an attachment API nor marks the planned VP delivered.

Полезные требования и идеи Go/.NET извлечены в [draft-наработки кеширования](../../../draft/service/cache/data.md). Материал описывает поведение, границы текущего подхода, ограничения прежнего решения и открытые вопросы без зависимости от старых скилов. Реализация VP сейчас не выполняется. При будущей работе использовать либо явно отклонить эти идеи, а затем убрать ненужный draft.
