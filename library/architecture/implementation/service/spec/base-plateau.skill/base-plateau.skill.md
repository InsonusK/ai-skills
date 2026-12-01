---
name: base-plateau
description: The base plateau every application of the architecture catalog starts from — a program that starts, runs exactly one command, reports its result and exits — with its four layers, the direction of their dependencies, the command registry, the runner of the entry points, and the composition root a variation point attaches to
whenToUse: when you create a new service or CLI application from the architecture catalog, when you write or review a variation point (an API, a client, a store, TaskBox, ...) that attaches to the base plateau, or when you check whether an application still keeps the base plateau's layer and dependency rules
updated: 20261201
tags:
  - stack
  - concern/architecture
  - app-type/service
  - app-type/cli
adr:
  - adr/one-startup-command.md
---

# Goal
- **Runs with no variation point** - The application starts, runs its one startup command, reports the result, and exits with a code that tells success, a rejected command, and a failure apart.
- **Layers from the start** - The application already has the api, command, and domain layers of [app-layers](library/develop/core/app-layers.skill/app-layers.skill.md), so a variation point adds to a layer instead of inventing one.
- **One surface for every entry** - Every entry point — the startup command here, an API variation point later — reaches the application only through commands and their handlers.
- **Variation points attach, never edit** - A variation point joins the application with its own package plus lines in the composition root; no other file of the base plateau changes — how, in [base-plateau-extension](library/architecture/implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md).

# Core Principle
- **Nothing outside the process** - The base plateau uses no store, client, broker, or listener; each of them arrives as a variation point. Decision recorded in [one-startup-command](./adr/one-startup-command.md).
- **A command is any request** - The base plateau does not split reads from writes; an operation that only reads is still a command with a handler.
- **The composition root is the seam** - Every concrete type is built in one place, so a variation point attaches by adding lines there.

@import "./diagrams/concept.mmd" {as="mermaid"}

# Scope
- Covers what the base plateau contains, for every stack; the dependency map belongs to [app-layers](library/develop/core/app-layers.skill/app-layers.skill.md), and how a variation point attaches is [base-plateau-extension](library/architecture/implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md)'s.
- The implementation for each stack is described in its stack-specialized extension: `base-plateau-in-go`, `base-plateau-in-dotnet`, `base-plateau-in-python`.

# Rule

## MUST

### Build the base on app-layers
Build the base plateau with exactly the layers filled below, following [app-layers](library/develop/core/app-layers.skill/app-layers.skill.md#keep-each-part-in-its-layer-and-its-calls-downward) for topology and the requirements identified in its layer table's `Implementation contract` column for each implemented layer.

| Layer | In the base plateau |
|---|---|
| api | the startup entry only; every API variation point adds an entry beside it |
| command | the commands, their results and handlers, the command registry, the handler contract, the command middleware, the error kinds |
| domain | the entities and domain services |
| service, infrastructure | empty — each arrives with a service variation point |
| composition root | construction of every concrete type, the base settings |

- Risk: a layer missing from the base is created differently by the first variation point that needs it, and the next variation point finds a second shape.
- Fix: create the three layers in the base, even when the sample has one command.

### Use the common command handler contract
Use [the command layer's handler contract](library/develop/core/app-command-layer.skill/app-command-layer.skill.md#one-handler-per-command-one-handler-contract) for every base command.
- Risk: a local handler shape cannot receive the same middleware or dispatch path as a nested command.
- Fix: register implementations of the common handler contract rather than define a second base-specific contract.

### Errors carry a kind of error-kinds
Give every error a caller can act on one kind of [error-kinds](library/develop/core/error-kinds.skill/error-kinds.skill.md), exposed by the command layer, and leave a failure of the service with none.
- Risk: an entry point that cannot tell a rejected command from a failure answers a typo with a server error, or a crash with a validation message.
- Fix: every such error carries its kind, its message for the caller, and, when a technical failure lies behind it, that failure as its cause; an entry point answers the kind through error-kinds' table and the message, never an individual error or its cause; the "command failed" record writes the cause apart, as `cause`.

### Startup command reports through the process interface
Run the startup command once, write its result to standard output as one machine-readable line, write logs to standard error, and exit `0` on success, `2` when the command is rejected as invalid, and `1` on any other failure.
- Risk: a script or a scheduler starting the process cannot tell its outcome apart, and logs mixed into the output break whoever reads the result.
- Fix: the startup entry encodes the result; the exit code comes from the error kind through the runner of the entry points, which stays when the startup entry goes; the composition root names the command and builds its input from a setting the startup entry reads itself, so the setting goes away with the entry.

### Log through one handler, data only masked
Write every log record — the command logging middleware's, each entry point's, later each client's — through the one logger the composition root builds, with the data of the call (a command's parameters, a request's query, headers, and body) as one payload attribute, and let the handler alone decide what reaches the output: the base plateau's writes who, what, how long, and how it ended, and drops the payload; the logging variation point writes the payload masked.
- Violation: an entry point that formats the body into its message; a part that builds its own logger; a base handler that writes the payload as it is.
- Risk: a secret in a request reaches the log of every service that did not attach the logging variation point; a part with its own format cannot be masked or correlated by any handler.
- Fix: a pair of records per call at each layer, so the log reads top-down as the call ran — "command called" then "command handled" (with the result) or "command failed" (repeating the command) by the command logging middleware, "received" then "answered" by each entry point with the request id in the context — the data as the payload attribute and the out record marked failed or not.

### Run every entry point through one runner
Start the entry points in the composition root's `entries` section as a list run together by one runner of the base plateau: it runs them at once, stops all when the first ends — its work done, its failure, or termination — and turns the outcome into the exit code by the error kind.
- Violation: two entry points started one after the other, the second never reached; a variation point that writes its own concurrent start beside another's.
- Risk: every pair of variation points becomes a combination someone has to describe and code, which is what the base plateau exists to prevent; a process with one failed entry point and one live one looks healthy and serves half its API.
- Fix: a variation point adds its entry point to the list, or replaces the startup entry with it; it never starts one itself.

### Concrete types built only in the composition root
Construct every concrete type — services, middleware, entry points — in the composition root, in its three marked sections `services`, `handlers`, and `entries`; the handlers are built by the command registry the `handlers` section calls, from the services and middleware the composition root gives it.
- Violation: a handler that constructs its own store, or an entry point that constructs its handler.
- Risk: a variation point cannot replace or wrap what another package builds for itself, so it has to edit that package.
- Fix: the composition root builds the object and passes it in; a variation point adds its lines to the matching section.

### Variation points attach only through the extension points
Attach a variation point only as [base-plateau-extension](library/architecture/implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md) describes — its own directories plus lines at the extension points, middleware given as ordered lists — and never by editing another file of the base plateau.
- Risk: two variation points editing the same base file must be described together, and every combination becomes a separate project description.
- Fix: follow base-plateau-extension's rules and its attach check.

### Examples show the build, not the testing contract
Give the base plateau's example and every variation point's example the scenarios that prove their code and one command that runs them, and no testing tooling — test kinds, reports, badges, mutation testing.
- Risk: a change of the testing skills must be repeated in every example of the catalog, and the examples drift from them.
- Fix: the project's testing contract comes from the stack's conformance-testing skill; the stack extension names it.

### Pass the shared scenarios
Run every file of this skill's [conformance/](./conformance) unchanged in each stack's example, through a copy named in the stack skill's `conformance.copy` (`make conformance-sync`), as [conformance-scenarios-copied-into-each-stack](library/architecture/implementation/service/spec/vp-logging.skill/adr/conformance-scenarios-copied-into-each-stack.md) decides. Every VP example runs these too, since it holds the base's code; an API variation point leaves out `startup`, whose code it deletes.
- Violation: a stack rewording a shared scenario or keeping its own copy of one; a scenario skipped because the stack fails it.
- Risk: the stacks drift apart under one name: a check one stack makes and another does not is a defect found in one and left open in the others.
- Fix: step definitions are the stack's own; a scenario of a mechanism only one stack has goes in a `{name}-in-{stack}.feature` beside the copies; `bash library/architecture/test/check-conformance.sh` fails while a copy is missing or differs.

# Check list
- [ ] Every file of `conformance/` runs unchanged in each stack's example; `bash library/architecture/test/check-conformance.sh` passes.
- [ ] The application starts, runs its one startup command, writes the result as one line to standard output, logs to standard error, and exits `0`, `2`, or `1`.
- [ ] The api, command, and domain layers exist and follow [app-layers](library/develop/core/app-layers.skill/app-layers.skill.md)'s check list.
- [ ] Every command has one handler; every handler satisfies the one handler contract.
- [ ] Every error a caller can act on carries one kind of error-kinds.
- [ ] Every concrete type is constructed in the composition root, in the `services`, `handlers`, or `entries` section; the handlers by the command registry it calls.
- [ ] The `entries` section lists every entry point for the one runner; no entry point is started on its own.
- [ ] Every part logs through the composition root's logger with the data as the payload attribute; the base handler drops the payload.
- [ ] The base settings hold only the base plateau's own settings.
- [ ] A variation point attached to the application passes [base-plateau-extension](library/architecture/implementation/service/spec/base-plateau-extension.skill/base-plateau-extension.skill.md)'s check list.
- [ ] The examples hold scenarios and one command to run them, no testing tooling.
