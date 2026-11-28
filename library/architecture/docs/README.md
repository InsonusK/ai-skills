# Architecture documentation

Choose a repository kind, then read its feature map, VP map and ordered backlog.
A kind identifies an architectural family. CLI, HTTP/gRPC and message input are
interfaces of Service/Application, not separate kinds or programming stacks.

## Declared kinds

| Kind | Purpose | Documentation | Current VP implementations |
|---|---|---|---|
| `service` | Applications with domain behavior, selected input interfaces, storage and outbound capabilities | [Service / Application](service/README.md) | [spec](../spec/), [Go](../go/), [.NET](../dotnet/), [Python](../python/) |

[kinds.json](kinds.json) is the registry. Only Service is declared today.
Agent services describing teams of agents are a possible future family; no kind,
feature model or implementation is declared for them yet.

The [authoring procedures](../authoring/README.md) define how kinds, maps and VPs
are created. Current executable specs/stack skills keep their existing paths.
Before admitting a second kind, the planned layout transition moves Service to
`implementation/service/{spec,stack}` and updates registry links and consumers;
see [the task card](service/backlog/second-kind-layout.md).

[Legacy architecture audit](legacy-architecture.md) inventories older published families and transition blockers without declaring additional kinds.
