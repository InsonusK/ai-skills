---
name: vp-health-in-dotnet
description: The health variation point in dotnet — Api/Management copied from templates (MANAGEMENT_LISTEN_PORT, /health/live, /health/ready, /health, readiness checks read from the framework's health check registry, graceful stop) on the shared web host, and one management entry added to the EntryRunner list in Program.cs
whenToUse: when a dotnet application built on the base plateau runs as a long-running service, when a dotnet service variation point adds a readiness check, or when you review a dotnet service's health endpoints
updated: 20261201
tags:
  - stack/dotnet
  - concern/architecture
  - concern/ci
  - app-type/service
adr:
  - adr/ihealthcheck-as-the-readiness-check.md
---

# Goal
- **The health variation point in dotnet** - A dotnet application that keeps every property of [vp-health](library/architecture/implementation/service/spec/vp-health.skill/vp-health.skill.md); this skill details that skill's implementation for dotnet and restates none of its rules.
- **Attached by the listed changes only** - Attaching it adds files and changes only the base files [attach.allow](./attach.allow) names, which the repository's attach check verifies against [base-plateau-in-dotnet](library/architecture/implementation/service/dotnet/base-plateau-in-dotnet.skill/base-plateau-in-dotnet.skill.md)'s example.

# Core Principle
- **Copied whole, one entry in Program.cs** - `Api/Management/` is copied from templates and never edited; the application adds one `Entry`, and every dependency registers its own check.

```mermaid
---
config:
  treeView:
    showIcons: true
  themeVariables:
    treeView:
      labelColor: '#888'
      lineColor: '#999'
---

treeView-beta
    src/App/App.Host/Api/
        Hosting/WebHost.cs ## copied; the same in every web entry point (HTTP, management, gRPC)
        Management/ ## copied from templates, never edited
            ManagementConfig.cs ## MANAGEMENT_LISTEN_PORT (8081)
            ManagementServer.cs ## RunAsync, ReadinessCheck, /health/live /health/ready /health
```

# Rule

## MUST

### Fill the service namespace
Fill `{service-namespace}` with the application's namespace root from [the namespace convention](library/develop/dotnet/app-layers-in-dotnet.skill/app-layers-in-dotnet.skill.md#qualify-namespaces-with-the-service-name) before copying this skill's templates.
- Risk: an unfilled identifier does not compile, while a different root in each file splits the service's types.
- Fix: substitute the same identifier in every delivered source, preserve template logic, and verify no `{service-namespace}` remains in application sources.

### Copy the entry point from templates
Copy, after [namespace substitution](#fill-the-service-namespace), [ManagementConfig.cs](./templates/src/App/App.Host/Api/Management/ManagementConfig.cs) and [ManagementServer.cs](./templates/src/App/App.Host/Api/Management/ManagementServer.cs) to `src/App/App.Host/Api/Management/` and [WebHost.cs](./templates/src/App/App.Host/Api/Core/Hosting/WebHost.cs) to `Api/Core/Hosting/` unless another web entry point already put it there; in `App.Host.csproj` add `<FrameworkReference Include="Microsoft.AspNetCore.App" />` and remove the `Microsoft.Extensions.DependencyInjection` and `Microsoft.Extensions.Logging` package references the framework brings.
- Risk: a retyped server drifts in its readiness answer or shutdown from every other dotnet service of the catalog; a second, different `WebHost.cs` breaks the HTTP or gRPC entry point it is shared with.
- Fix: copy the files; `bash library/architecture/test/check-vp-attach.sh` in this repository fails when two variation points add `WebHost.cs` differently.

### Add the management entry in Program.cs
Register the management entry with `services.AddManagement()` in `// [entries]` of `Program.cs`, beside the entries already there; how the list runs is the base plateau's [entry runner](library/architecture/implementation/service/dotnet/base-plateau-in-dotnet.skill/glossary/entry-runner.md).

```csharp
// [entries] - every entry point, registered as an Entry and run together by EntryRunner.
services.AddHttpApi(middlewares: []); // already there
services.AddManagement();
```

- Violation: the health endpoints mapped on the HTTP API's application; `MapHealthChecks`; `ManagementServer.RunAsync` awaited outside `RunAllAsync`; another registration removed or changed.
- Risk: health served on the API port is published through the ingress; a server started outside the list keeps the process half-alive when another entry point fails.
- Fix: one registration, nothing else in `Program.cs` but `using App.Host.Api.Management;`.

### Read the readiness checks from the registry
Register a dependency's [readiness check](./glossary/readiness-check.md) with `AddHealthChecks()` in the registration of the variation point that brings the dependency, in the application's container; `AddManagement()` takes no argument and reads every registration when the entry starts.

@import "./diagrams/readiness-registry.mmd" {as="mermaid"}

```csharp
// in the service variation point's own registration, e.g. AddPostgres
services.AddHealthChecks().AddNpgSql(config.Dsn, name: "database");
```

- Violation: a check written inside `Api/Management`; a check that sends a command; a check that needs a scoped service; a line for a check in `Program.cs`.
- Risk: the copied folder must be edited for every dependency, and the next copy of the templates loses the check; a scoped service has no scope at the root of the container and stops the start.
- Fix: a ready-made check (`AspNetCore.HealthChecks.*`) or a small class of the dependency's infrastructure with a connection of its own, registered beside that infrastructure. Decision recorded in [ihealthcheck-as-the-readiness-check](./adr/ihealthcheck-as-the-readiness-check.md).

### Probe the management port
Fill the deployment templates of [devops-service-deploy](library/devops/core/devops-service-deploy.skill/devops-service-deploy.skill.md) with `{health-port}` = `8081`, and expose `8081` from the container without routing it through the ingress.
- Risk: probes left on 8080 fail on a gRPC-only service and pass through the API port on an HTTP one.
- Fix: every probe, `healthcheck`, and verification `curl` names 8081.

### Cover the entry point with scenarios
Copy the example's `src/App/App.Host.Tests/features/Management/` and `Steps/Management/`, with `Steps/CapturedLogs.cs` and `Steps/FreePort.cs` unless the HTTP variation point already put them there, and add `Microsoft.AspNetCore.TestHost` to the test project.
- Risk: a variation point without scenarios lets a change of the readiness answer or the shutdown reach production unnoticed.
- Fix: the steps name the management port in their text (`the management status should be 200`), so they never collide with the HTTP variation point's in the one test project of `App.Host`; `make test` passes.

# Check list
- [ ] `Api/Management/{ManagementConfig,ManagementServer}.cs` and `Api/Core/Hosting/WebHost.cs` are copies of the templates; `App.Host.csproj` references `Microsoft.AspNetCore.App`.
- [ ] `// [entries]` has `services.AddManagement()`; every other registration is unchanged.
- [ ] Every readiness check is registered with `AddHealthChecks()` by the variation point that brings the dependency.
- [ ] The deployment's probes name port 8081.
- [ ] `make test` passes; `bash library/architecture/test/check-vp-attach.sh` in this repository reports no base file changed beyond [attach.allow](./attach.allow).

# Example
One call of the example, each part with its class and file:

@import "./diagrams/example-flow.mmd" {as="mermaid"}

- [examples/](./examples/README.md) — the base plateau's to-do planner with the health endpoints attached: `make test`; a scenario of `serve.feature` registers a check as a variation point does.
- [glossary/](./glossary/README.md) — how the three [health endpoints](./glossary/health-endpoints.md) differ, and how a [readiness check](./glossary/readiness-check.md) works.
