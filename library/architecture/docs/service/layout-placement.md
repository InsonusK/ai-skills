# Layout placement and ownership evidence

This view is derived from [placements.json](../../agent/layout-placement/placements.json), the existing allow manifests, actual example/template files and the three language ownership tables. It checks physical placement and definition ownership; it does not prove runtime ordering or synthesize one executable application containing all VPs. Patterns describe this catalog's concrete sample roots; they are not application naming instructions. Directory diagrams are maintained separately.

## Coverage

42 example contexts (including three bases), 1188 introduced-file claims, 208 template placements and 309 permitted base change/deletion contributions were checked.

| Stack | Contract owner | State | Contexts | Required concrete paths |
|---|---|---|---:|---:|
| go | base-plateau | delivered | 1 | 24 |
| go | base-plateau-extension | delivered | 1 | 2 |
| go | vp-http-api | delivered | 2 | 9 |
| go | vp-grpc-api | delivered | 1 | 6 |
| go | vp-cli-api | delivered | 1 | 1 |
| go | vp-health | delivered | 1 | 1 |
| go | vp-logging | delivered | 1 | 1 |
| go | vp-http-client | delivered | 1 | 11 |
| go | vp-grpc-client | delivered | 1 | 13 |
| go | vp-client-retry | delivered | 1 | 1 |
| go | vp-postgres | delivered | 1 | 9 |
| go | vp-unit-of-work | delivered | 1 | 5 |
| go | vp-row-version | delivered | 1 | 9 |
| go | vp-external-id | planned | 0 | 0 |
| dotnet | base-plateau | delivered | 1 | 42 |
| dotnet | base-plateau-extension | delivered | 1 | 15 |
| dotnet | vp-http-api | delivered | 2 | 10 |
| dotnet | vp-grpc-api | delivered | 1 | 6 |
| dotnet | vp-cli-api | delivered | 1 | 3 |
| dotnet | vp-health | delivered | 1 | 4 |
| dotnet | vp-logging | delivered | 1 | 19 |
| dotnet | vp-http-client | delivered | 1 | 14 |
| dotnet | vp-grpc-client | delivered | 1 | 14 |
| dotnet | vp-client-retry | delivered | 1 | 2 |
| dotnet | vp-postgres | delivered | 1 | 26 |
| dotnet | vp-unit-of-work | delivered | 1 | 12 |
| dotnet | vp-row-version | delivered | 1 | 7 |
| dotnet | vp-external-id | planned | 0 | 0 |
| python | base-plateau | delivered | 1 | 30 |
| python | base-plateau-extension | delivered | 1 | 2 |
| python | vp-http-api | delivered | 2 | 16 |
| python | vp-grpc-api | delivered | 1 | 5 |
| python | vp-cli-api | delivered | 1 | 1 |
| python | vp-health | delivered | 1 | 1 |
| python | vp-logging | delivered | 1 | 1 |
| python | vp-http-client | delivered | 1 | 16 |
| python | vp-grpc-client | delivered | 1 | 18 |
| python | vp-client-retry | delivered | 1 | 1 |
| python | vp-postgres | delivered | 1 | 12 |
| python | vp-unit-of-work | delivered | 1 | 5 |
| python | vp-row-version | delivered | 1 | 9 |
| python | vp-external-id | planned | 0 | 0 |

## Shared physical files

A fixed alias must be explicitly declared with its providers/evidence and remain byte-identical. Application-owned illustrations have one application owner and multiple contributions; differing examples are not overwrite-ready or automatically mergeable code. Alternative modes of one realization are compared as alternatives, not simultaneously selected definitions. No example ancestry edge becomes a mandatory product prerequisite.

| Stack | Relative path | Disposition | Contributing contracts |
|---|---|---|---|
| dotnet | `src/App/App.Host.Tests/Steps/CapturedLogs.cs` | identical-fixed-alias | vp-grpc-api, vp-health, vp-http-api |
| dotnet | `src/App/App.Host.Tests/Steps/FreePort.cs` | identical-fixed-alias | vp-grpc-api, vp-health, vp-http-api |
| dotnet | `src/App/App.Host.Tests/Steps/RpcStatusSteps.cs` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| dotnet | `src/App/App.Host.Tests/features/rpcstatus.feature` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| dotnet | `src/App/App.Host/Api/Core/Errors/RpcStatus.cs` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| dotnet | `src/App/App.Host/Api/Core/Hosting/WebHost.cs` | identical-fixed-alias | vp-grpc-api, vp-health, vp-http-api |
| dotnet | `src/Client/Core/Client.Abstractions/ApiOutcomes.cs` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Core/Client.Abstractions/Client.Abstractions.csproj` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Core/Client.Pipeline.Tests/Client.Pipeline.Tests.csproj` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Core/Client.Pipeline.Tests/Steps/PipelineSteps.cs` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Core/Client.Pipeline.Tests/features/pipeline.feature` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Core/Client.Pipeline/Client.Pipeline.csproj` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Core/Client.Pipeline/ClientPipeline.cs` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client.Abstractions/ITodoClient.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client.Abstractions/Todo.Client.Abstractions.csproj` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client.Abstractions/TodoItemDto.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client.Tests/Steps/TodoApiSteps.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client.Tests/Todo.Client.Tests.csproj` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client.Tests/features/contract.feature` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client.Tests/features/plan-items.feature` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client/Mock/TodoMock.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client/Todo.Client.csproj` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Client/Todo/Todo.Client/TodoClient.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Modules/Todo/Todo.Application.Tests/Commands/Steps/ItemListsSteps.cs` | application-contributors | vp-http-api, vp-postgres |
| dotnet | `src/Modules/Todo/Todo.Application.Tests/Commands/Steps/PlanRemoteItemsSteps.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Modules/Todo/Todo.Application.Tests/Commands/features/item-lists-in-dotnet.feature` | application-contributors | vp-http-api, vp-postgres |
| dotnet | `src/Modules/Todo/Todo.Application.Tests/Commands/features/plan-remote-items.feature` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Modules/Todo/Todo.Application.Tests/Common/Steps/CommandOutcome.cs` | application-contributors | vp-http-api, vp-postgres |
| dotnet | `src/Modules/Todo/Todo.Application/Commands/AddItemHandler.cs` | application-contributors | vp-http-api, vp-postgres |
| dotnet | `src/Modules/Todo/Todo.Application/Commands/ListItemsHandler.cs` | application-contributors | vp-http-api, vp-postgres |
| dotnet | `src/Modules/Todo/Todo.Application/Commands/PlanRemoteItemsHandler.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Modules/Todo/Todo.Application/Services/IRemotePlanner.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Modules/Todo/Todo.Commands/AddItemCommand.cs` | application-contributors | vp-http-api, vp-postgres |
| dotnet | `src/Modules/Todo/Todo.Commands/ListItemsCommand.cs` | application-contributors | vp-http-api, vp-postgres |
| dotnet | `src/Modules/Todo/Todo.Commands/PlanRemoteItemsCommand.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Service/Todo/Todo.Service.Tests/Steps/RemotePlannerSteps.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Service/Todo/Todo.Service.Tests/Todo.Service.Tests.csproj` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Service/Todo/Todo.Service.Tests/features/remote-planner.feature` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Service/Todo/Todo.Service/RemotePlannerErrors.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Service/Todo/Todo.Service/RemotePlannerService.cs` | application-contributors | vp-grpc-client, vp-http-client |
| dotnet | `src/Service/Todo/Todo.Service/Todo.Service.csproj` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/api/core/rpcstatus/features/kind-in-go.feature` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| go | `internal/api/core/rpcstatus/features/rpcstatus.feature` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| go | `internal/api/core/rpcstatus/rpcstatus.go` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| go | `internal/api/core/rpcstatus/test/runner_test.go` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| go | `internal/api/core/rpcstatus/test/steps_test.go` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| go | `internal/client/core/outcome/outcome.go` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/client/core/pipeline/features/pipeline.feature` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/client/core/pipeline/pipeline.go` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/client/core/pipeline/test/runner_test.go` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/client/core/pipeline/test/steps_test.go` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/client/todoapi/contract/dto.go` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/client/todoapi/features/contract.feature` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/client/todoapi/features/plan-items.feature` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/client/todoapi/mock/todoapi_mock.go` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/client/todoapi/test/runner_test.go` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/client/todoapi/test/world_test.go` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/client/todoapi/todoapi.go` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/command/features/plan-remote-items.feature` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/command/plan_remote_items.go` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/command/test/plan_remote_items_steps_test.go` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/service/features/remote-planner.feature` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| go | `internal/service/remote_planner.go` | application-contributors | vp-grpc-client, vp-http-client |
| go | `internal/service/test/runner_test.go` | application-contributors | vp-grpc-client, vp-http-client, vp-postgres |
| go | `internal/service/test/world_test.go` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/api/core/rpcstatus/__init__.py` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| python | `src/todo/api/core/rpcstatus/features/rpcstatus.feature` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| python | `src/todo/api/core/rpcstatus/rpcstatus.py` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| python | `src/todo/api/core/rpcstatus/test/rpcstatus_steps_test.py` | identical-fixed-alias | vp-grpc-api, vp-http-api |
| python | `src/todo/client/__init__.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/client/core/__init__.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/client/core/outcomes.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/client/core/pipeline/__init__.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/client/core/pipeline/features/pipeline.feature` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/client/core/pipeline/pipeline.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/client/core/pipeline/test/pipeline_steps_test.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/__init__.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/dto.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/features/contract.feature` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/features/plan-items.feature` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/mock/__init__.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/mock/todo_api_mock.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/test/todo_api_steps_test.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/client/todo_api/todo_api.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/command/features/plan-remote-items.feature` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/command/plan_remote_items.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/command/test/plan_remote_items_steps_test.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/gen/__init__.py` | application-contributors | vp-grpc-api, vp-grpc-client |
| python | `src/todo/infrastructure/__init__.py` | application-contributors | vp-grpc-client, vp-http-client, vp-postgres |
| python | `src/todo/service/__init__.py` | application-contributors | vp-grpc-client, vp-http-client, vp-postgres |
| python | `src/todo/service/errors.py` | application-contributors | vp-grpc-client, vp-http-client, vp-postgres |
| python | `src/todo/service/features/remote-planner.feature` | identical-fixed-alias | vp-grpc-client, vp-http-client |
| python | `src/todo/service/remote_planner.py` | application-contributors | vp-grpc-client, vp-http-client |
| python | `src/todo/service/test/remote_planner_steps_test.py` | identical-fixed-alias | vp-grpc-client, vp-http-client |

## Existing elements and contributions

Allowed changes/deletions retain the element's original example-definition owner and add the current contributor. The allow list authorizes an edit, not its commutativity or dispatch order. The full contribution inventory is available with `python3 library/architecture/agent/layout-placement/check.py --inventory`; unresolved behavioral composition remains with its own workpackage.

## Maintenance and checks

Edit the maintained placement model when a delivered element moves, a path/owner is introduced or a shared unit's providers change. Each owner lists allowed introduction areas and required concrete evidence paths; every introduced example file and every template target is checked. Application-slot declarations need evidence; actual template targets are fixed contributions even inside an application area, and neither an application mask nor a template can silently override the other side of a collision. A planned path has no fabricated example or required concrete file.

Run `python3 library/architecture/agent/layout-placement/check.py --write` to refresh this derived view after validating a deliberate model/source change, then run without `--write` and execute its behavioral tests. The command never infers readiness from folders and never auto-generates ownership permissions. Keep template content parity, conformance, attach and runtime checks as separate obligations; this is a placement/ownership gate, not a replacement for them.
