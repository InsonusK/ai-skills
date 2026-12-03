# Architecture documentation

Choose a repository kind, then read its feature map, VP map and ordered backlog. A kind identifies an architectural family. CLI, HTTP/gRPC and message input are interfaces of Service/Application, not separate kinds or programming stacks.

## Declared kinds

| Kind | Purpose | Documentation | Current VP implementations |
|---|---|---|---|
| `service` | Applications with domain behavior, selected input interfaces, storage and outbound capabilities | [Service / Application](service/README.md) | [spec](../implementation/service/spec), [Go](../implementation/service/go), [.NET](../implementation/service/dotnet), [Python](../implementation/service/python) |

[kinds.json](kinds.json) is the registry. Only Service is declared today. Agent services describing teams of agents are a possible future family; no kind, feature model or implementation is declared for them yet.

The [authoring procedures](../authoring/README.md) define how kinds, maps and VPs are created. Current executable specs/stack skills keep their existing paths. The owner has scheduled the layout transition within the current refactoring workpackage, without admitting another kind; it moves Service to `implementation/service/{spec,stack}` and updates registry links and consumers; see [the task card](service/backlog/second-kind-layout.md).

The [legacy migration review anchor](legacy-architecture.md) inventories retained contracts, proposed destinations, consumer evidence and the decisions required before migration. The existing Service backlog owns the package.
