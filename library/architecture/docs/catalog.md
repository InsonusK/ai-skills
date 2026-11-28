# Features and variation points

This catalog describes the Service/Application capability model plus its attachable architectural choices.
A **feature** is an application capability; a **variation point (VP)** records the
choice, its alternatives and its guarantees. A stack skill realizes that choice.
An executable example demonstrates a selected composition; it does not prescribe
the only application in which the VP can be used.

## Read the catalog

| View | Use it to answer |
|---|---|
| [Feature map](feature-map.md) | What capabilities are common or variable in the intended Service/Application family? |
| [Feature-to-VP coverage](feature-vp-coverage.md) | Which parts of those features are covered by current/planned VPs, and where are the gaps? |
| [VP map](vp-map.md) | Which choice realizes a capability, what alternatives exist, and where are the constraints defined? |
| [Dependencies](dependencies.md) | What is required, which prerequisites form an OR group, and what is only example lineage or an unresolved relation? |
| [Roadmap](roadmap.md) | Which current specs have Go/.NET/Python realizations, and what remains planned or undecided? |
| [Decision index](decisions.md) | Which skill owns a decision and its considered alternatives? |
| [Base capabilities](base-capabilities.md) | Which contract owns each structural boundary? |
| [Go layout](layouts/go.md), [.NET layout](layouts/dotnet.md), [Python layout](layouts/python.md) | Where does each selected capability place its code? |

The maps cover the current integration catalog, not the historical catalogs under
`library/{stack}/architecture`. Planned capabilities have no invented realization
links. `planned-*` keys explicitly identify entries without an approved VP name.
The older plateau/solution assembly pipeline remains separate from this model;
its terminology and combination-based plateau generation do not apply unchanged.

## Read dependencies precisely

A VP may have multiple prerequisites, so dependencies form a graph. Arrows point
from the dependent to the prerequisite. `requires-any` keeps its targets as one
OR group. A per-table classification or selected API mode can add a conditional
requirement without imposing it on every application.

For example, retry needs an HTTP or gRPC client; it does not require both. DB and
health meet through readiness without requiring each other. PostgreSQL examples
use HTTP in Go/Python and CLI in .NET; those are example-built-on relations.
The current HTTP proto mode explicitly co-hosts gRPC according to its Scope;
sharing a proto schema alone is a separate contract relation.

## Client and service boundary

Client owns selected API operations, protocol mechanics, call policies,
client-owned logical API DTOs and normalized technical outcomes. Service adapts
those DTOs and operations to the consumer's Domain Model. It can compose clients
of one external system. Cross-system composition belongs above service; services
do not call other services.

@import "./diagrams/client-service.mmd" {as="mermaid"}

The [API DTOs mapped by service decision](../../develop/core/api-client.skill/adr/api-dtos-returned-to-service.md)
and [protocol-neutral contract](../../develop/core/api-client.skill/adr/protocol-neutral-client-contract.md)
record these boundaries. Equivalent HTTP/gRPC implementations preserve the
logical contract and service; changing the logical API can change service
implementation while its consumer-facing contract remains stable if the
capability is still available. Protocol diagnostics remain available as causes.

.NET project names express external responsibility: `{ApiName}.Client` and
`{ApiServiceName}.Service`, independently of the consuming module. The
[.NET naming decision](../../develop/dotnet/app-layers-in-dotnet.skill/adr/external-system-service-and-api-client-names.md)
records the mapping. This is one stack's realization of the shared boundary.

## Maintenance

[catalog.json](catalog.json) owns the reference-derived Service feature hierarchy, typed feature relations, independent VP coverage, choice questions,
planned scope, typed relations and evidence. Skills/ADRs own normative contracts;
current spec/stack paths, example lineage and active ADRs are discovered directly
from those assets. Status is a view over these sources, not a second hand-edited
README table. Historical roadmap evidence links to a [frozen parent snapshot](../agent/design-rethink/wave-3/roadmap-source.md),
so checks also work in shallow checkouts without fetching old commits.

The [Service reference](../../common-workflow/architecture/design/plateau-map/feature-map-create.skill/templates/web-service-common-features/web-service-common-features.md)
is the taxonomy source, now including CLI input. Preserve its Common/testing,
storage, task-criticality and dispatch dependencies. Missing VP realization does
not remove a feature. Input-interface choice and process lifetime remain distinct.

After a feature, VP, contract or realization changes, update the evidence/model
and affected [layout ownership](base-capabilities.md), then regenerate/check from
the repository root:

```sh
python3 library/architecture/agent/design-rethink/wave-3/catalog.py --write
python3 library/architecture/agent/design-rethink/wave-3/catalog.py
python3 library/architecture/agent/design-rethink/check.py
```

The checks preserve every reference feature, Common member and typed dependency/choice group, and cover current-spec and realization coverage, feature/VP links, graph
endpoints and OR groups, baseline paths, evidence anchors, active ADR registration,
example bases, generated-view freshness and unconditional prerequisite cycles.
They do not prove all feature combinations execute, approve unresolved designs,
or replace runtime conformance tests. Conditional table-policy cycles are not
build-order cycles. Every changed Mermaid file must also pass Mermaid's parser.
