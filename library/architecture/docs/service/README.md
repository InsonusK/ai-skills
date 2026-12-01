# Service / Application architecture

Service is a repository family with domain behavior and selectable interfaces, storage and outbound capabilities. A member may be a CLI, a hosted API, a message processor or a worker composition. Interface choice and process lifetime are separate: a CLI can enqueue tasks for a separately running worker.

## Start here

| Document | What it tells you |
|---|---|
| [Feature map](feature-map.md) | Planned capabilities, their meaning/dependencies, realizing VPs and coverage in each language |
| [VP map](vp-map.md) | Planned/current choices, features they cover, applicable languages, spec and language status |
| [Ordered backlog](backlog/README.md#queue) | Which task to take next, what it depends on and the context/acceptance criteria in its card |

The capability hierarchy preserves the established Service reference and adds CLI to synchronous input. Common/TestConformance and storage/task guarantees are not removed because current VP delivery is incomplete. The maps describe this kind; implementation paths use `architecture/implementation/service/spec` and `architecture/implementation/service/{stack}`.

## Detailed reference

[Go layout](layouts/go.md), [.NET layout](layouts/dotnet.md), [Python layout](layouts/python.md), [base capabilities](base-capabilities.md), [VP dependency detail](vp-dependencies.md), [placement/ownership evidence](layout-placement.md), and [decision index](decisions.md). These are supporting views; status and feature/VP coverage are in the two maps.

## Backlog

The [queue](backlog/README.md#queue) is the task index and proposed work order. Feature dependencies describe valid architecture choices; task order also reflects priority, context and readiness. They are not the same graph.

## Maintenance

Apply [architecture-documentation](../../authoring/architecture-documentation.skill/architecture-documentation.skill.md) as the reusable catalog documentation contract; paths, source format and validation commands below are this catalog's local binding.

[catalog.json](catalog.json) records capabilities, feature relations, VP links, explicit readiness/applicability and evidence. Spec and stack files own their normative implementation contracts. A file appearing on disk never marks a VP implemented automatically; a readiness update requires reviewed delivery and appropriate checks. Feature status distinguishes mapped, partial and unmapped coverage rather than pretending that one sample proves the whole family.

```sh
python3 library/architecture/agent/design-rethink/wave-3/catalog.py --write
python3 library/architecture/agent/design-rethink/wave-3/catalog.py
python3 library/architecture/agent/design-rethink/check.py
```

Checks validate links, declared kinds, model/reference coverage, explicit status references, groups/dependencies, task cards and generated-view freshness. The placement gate validates declared introduction areas, concrete example/template evidence, physical ownership-table bindings and shared-file rules; it does not prove runtime order or automatically combine application code. Runtime changes additionally require the affected examples' executable tests.

[Current completion review](current-architecture-review.md) records remaining requirements, confirmed repairs and release-scope decisions before final acceptance.
