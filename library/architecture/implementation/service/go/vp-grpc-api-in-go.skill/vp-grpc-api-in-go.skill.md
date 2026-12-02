---
name: vp-grpc-api-in-go
description: The gRPC API variation point in Go — internal/api/grpc/pipeline copied from templates (settings, the generic Call, the server with reflection and graceful stop, the call log, panic recovery), one {Service}Handler per proto service in internal/api/grpc/endpoint, the registration in internal/api/grpc/services.go, the proto contract with buf generation, and the startup entry replaced by grpcapi.Entry in main.go with its list of interceptors
whenToUse: when a Go application built on the base plateau must be served over gRPC, when you serve a new command over gRPC in such an application, or when you review its internal/api/grpc package
updated: 20261201
tags:
  - stack/go
  - concern/architecture
  - app-type/service
---

# Goal
- **The gRPC variation point in Go** - A Go application that keeps every property of [vp-grpc-api](library/architecture/implementation/service/spec/vp-grpc-api.skill/vp-grpc-api.skill.md); this skill details that skill's implementation for Go and restates none of its rules.
- **Attached by the listed changes only** - Attaching it adds files and changes only the base files [attach.allow](./attach.allow) names, which the repository's attach check verifies against [base-plateau-in-go](library/architecture/implementation/service/go/base-plateau-in-go.skill/base-plateau-in-go.skill.md)'s example.

# Core Principle
- **Copied once, written per command** - The entry point is split as [app-layers-in-go](library/develop/go/app-layers-in-go.skill/app-layers-in-go.skill.md#split-each-entry-point-into-pipeline-endpoint-and-registration) requires: `pipeline/` is copied from templates and never edited; per command the application writes, in its service's file of `endpoint/`, a handler field, a method, and its two mappings.

@import "./diagrams/file-layout.mmd" {as="mermaid"}

# Rule

## MUST

### Copy the entry point from templates
Fill and copy [config.go](./templates/internal/api/grpc/pipeline/config.go), [call.go](./templates/internal/api/grpc/pipeline/call.go), and [server.go](./templates/internal/api/grpc/pipeline/server.go) to `internal/api/grpc/pipeline/`, [calllog.go](./templates/internal/api/grpc/middleware/calllog/calllog.go) and [answerfailures.go](./templates/internal/api/grpc/middleware/answerfailures/answerfailures.go) to `internal/api/grpc/middleware/{calllog,answerfailures}/`, and `rpcstatus.go` of [error-kinds-in-go](library/develop/go/error-kinds-in-go.skill/error-kinds-in-go.skill.md) with its scenarios (the example's `internal/api/core/rpcstatus/`) unless another entry point already put them there, replacing `{module-path}` with the module path from `go.mod`.
- Risk: a retyped server drifts in its error mapping, panic recovery, or shutdown from every other Go service of the catalog.
- Fix: copy the files; after filling, searching them for `{module-path}` returns nothing.

### Write the contract and generate its code
Write `docs/integration/api/{contract-name}/{file}.proto` as [todo.proto](./examples/docs/integration/api/todo/todo.proto) shows — `// version:` first, `package {name}.v{major};`, `option go_package = "{module-path}/gen/api/{contract-name}";` — and generate `gen/api/{contract-name}/` with `make proto-gen` from [buf.yaml](./templates/buf.yaml) and [buf.gen.yaml](./templates/buf.gen.yaml) at the repository root, per [api-develop-in-go](library/common-workflow/develop/api-develop-in-go.skill/api-develop-in-go.skill.md)'s layout. Without the HTTP form, the proto file has no `google.api.http` annotations, and buf needs neither the googleapis dependency nor `protoc-gen-openapiv2`.
- Violation: message types written by hand; generated files edited or not committed; a generator installed with `go install …@latest`.
- Risk: the server and its clients disagree on the wire format; an unpinned generator writes different code on another machine.
- Fix: the generators are `tool` lines of `go.mod` (see [Add the gRPC modules](#add-the-grpc-modules)); run `make proto-gen` after every proto change and commit the result.

### One file per service in the endpoint package
Write each service of the proto contract in its own file `internal/api/grpc/endpoint/{service}.go`, the counterpart of an ASP.NET controller: an exported `{Service}Handler` struct (`ItemsHandler`) with one `pipeline.Handler[TCommand, TResult]` field per method, filled from the command registry by `New{Service}Handler(handlers command.Handlers)`, its method `Service() grpcpipeline.Service` returning `{Desc, Impl}`, a server struct embedding the generated `Unsafe{Service}Server` with `var _ {pkg}.{Service}Server = …{}` beside it, one method per rpc returning `grpcpipeline.Call(ctx, handler, req, decode, encode)`, and a `decode` and an `encode` per method. Keep in `internal/api/grpc/services.go` only `Endpoints`, one field per service, `NewEndpoints(handlers command.Handlers)`, `Services(e Endpoints)`, `Interceptor`, an alias of `grpcpipeline.Interceptor`, and `Entry(handlers, logger, interceptors)`, the entry factory.
- Violation: a service's methods written in `pipeline/`; the server struct embedding `Unimplemented{Service}Server`; a generated message passed to a command.
- Risk: application code mixed into the copied package is lost when the templates are copied again; with `Unimplemented…` embedded, an rpc added to the proto file and forgotten here compiles and answers `UNIMPLEMENTED` in production.
- Fix: follow the example's [items.go](./examples/internal/api/grpc/endpoint/items.go) and [services.go](./examples/internal/api/grpc/services.go); the assertion fails the build when a method is missing.

### Replace the startup entry in main.go
Replace the startup `entry.Entry` in the `// [entries]` list of `cmd/{app}/main.go` with `grpcapi.Entry(handlers, logger, interceptors)`, given the command registry and the list of interceptors — empty until a variation point adds one, as [base-plateau-extension-in-go](library/architecture/implementation/service/go/base-plateau-extension-in-go.skill/base-plateau-extension-in-go.skill.md) describes — and delete `internal/api/startup/`.

```go
// [entries] - every entry point, one Entry each, run together by entry.RunAll.
err = entry.RunAll(ctx, logger,
	// the gRPC API: its calls wrapped by these interceptors, the first the
	// outermost, inside the call log
	grpcapi.Entry(handlers, logger, []grpcapi.Interceptor{}),
)
return entry.ExitCode(err)
```

- Violation: the settings loaded or the server built in `main.go`, the server run outside `entry.RunAll`, or the startup entry kept beside it.
- Risk: every line of the entry point's start in `main.go` is a line each later variation point's instruction must step around; a server started outside the list is not stopped when another entry point fails.
- Fix: import `grpcapi "{module-path}/internal/api/grpc"`; the server chains the call log, the panic recovery, and the answer by kind before the interceptors, so an interceptor rejects a call by returning an error of a kind; other entries of the list (health, HTTP) stay as they are.

### Add the gRPC modules
Add `google.golang.org/grpc` at `v1.84.0` and `google.golang.org/protobuf` at `v1.36.12`, and the generators as tools: `go get -tool github.com/bufbuild/buf/cmd/buf@v1.73.0 google.golang.org/protobuf/cmd/protoc-gen-go@v1.36.12 google.golang.org/grpc/cmd/protoc-gen-go-grpc@v1.6.2`; then `go mod tidy`.
- Risk: an unpinned version builds a different server or generates different code on another machine.
- Fix: commit `go.mod` and `go.sum` with these versions.

### Keep the fixed middleware inside the server
Let `grpcpipeline.Server` chain its fixed middleware from the logger `grpcapi.Entry` gives it — `calllog.Middleware` first, then `answerfailures.Middleware` (a panic as INTERNAL, an error of a kind as its status) — before the list of `Entry`, as [fixed-middleware-inside-the-entry](library/architecture/implementation/service/spec/base-plateau-extension.skill/adr/fixed-middleware-inside-the-entry.md) requires.

```go
// internal/api/grpc/pipeline/server.go, build
chain := append([]Interceptor{calllog.Middleware(s.logger), answerfailures.Middleware(s.logger)}, s.interceptors...)
```

- Violation: `calllog.Middleware` or `answerfailures.Middleware` given in `grpcapi.Entry`'s list; an interceptor that builds a status of its own.
- Risk: a call an interceptor rejects is answered `UNKNOWN` or unlogged; a panic stops the process.
- Fix: the copied `server.go`; the scenarios of `interceptor.feature` and `call.feature` hold the order, the rejection, and the panic.

### Cover the entry point with scenarios
Copy the example's `internal/api/grpc/pipeline/features/` and `test/` unchanged but for the module path in their imports: they cover the fixed code through an in-memory server (`bufconn`) and a test service of their own — the error mapping, a panic, the interceptors in their order and a call one rejects, reflection on and off, the settings, and `Run` with a call in flight during the stop. In `internal/api/grpc/endpoint/` write one feature per service, calling it through the generated client with its handlers faked (`pipeline.HandlerFunc`), and the contract scenario comparing `grpcapi.Services` with the services of the generated file descriptor; tag them `@type/api/grpc` and `@type/tech-check`.
- Risk: a variation point without scenarios lets a change in the error mapping or the shutdown reach production unnoticed; a service feature that repeats the error mapping grows the suite with every service and tests nothing new.
- Fix: a service feature checks only its own decoding and encoding; `make test` passes.

## SHOULD

### Serve a new command in its service's file
Serve a further command of an existing service by adding its rpc and messages to the proto file, running `make proto-gen`, and adding its field, its line of `New{Service}Handler`, its method, and its `decode` and `encode` to the service's file in `endpoint/`, and its scenario to the service's feature; the command itself joins the command registry; `main.go` does not change. A new service adds its file and feature, one field of `Endpoints`, one line each of `NewEndpoints` and `Services`, and one row of the contract scenario.

### Answer a deprecated rpc with grpcpipeline.Unimplemented
Return `grpcpipeline.Unimplemented("{Rpc} is deprecated since {version}")` from the method of an rpc marked `option deprecated = true`, calling no command; its HTTP form answers 501 with the same message.

# Check list
- [ ] `internal/api/grpc/pipeline/{config,call,server}.go`, `internal/api/grpc/middleware/{calllog,answerfailures}/` and `internal/api/core/rpcstatus/rpcstatus.go` are filled copies of the templates; no placeholder is left.
- [ ] `docs/integration/api/{contract-name}/{file}.proto` is versioned per api-develop; `make proto-gen` leaves no diff; the generators are `tool` lines of `go.mod`.
- [ ] Each proto service has its own file in `endpoint/` with its `{Service}Handler` and `Service()`, a server embedding `Unsafe{Service}Server` with the interface assertion, and per method its `decode` and `encode`; `services.go` holds only `Endpoints`, `NewEndpoints`, `Services`, `Interceptor`, and `Entry`.
- [ ] The `// [entries]` list of `main.go` has `grpcapi.Entry(handlers, logger, []grpcapi.Interceptor{...})`; `internal/api/startup/` is deleted.
- [ ] `make test` passes with the fixed code's features, one feature per service, and the contract scenario.
- [ ] `bash library/architecture/test/check-vp-attach.sh` in this repository reports no base file changed beyond [attach.allow](./attach.allow).

# Example
One call of the example, each part with its class and file:

@import "./diagrams/example-flow.mmd" {as="mermaid"}

- [examples/](./examples/README.md) — the base plateau's to-do planner with the gRPC API attached: `make run`, `make test`.
