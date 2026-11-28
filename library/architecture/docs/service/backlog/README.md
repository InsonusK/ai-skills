# Service backlog

This is the task index and recommended execution order for the current Service
catalog. Order is a work plan, not the feature-dependency graph. A Deferred or
Needs decision item does not block independent Ready work below it; start only
when its condition is satisfied. Each card records origin, scope, prerequisites,
expected result, validation and unresolved decisions.

## Queue

| Order | Task | Status | Start condition |
|---|---|---|---|
| 1 | [Organize kind-specific architecture documentation](catalog-documentation.md) | Ready | Current PR #319; review the readable kind/maps/queue shape |
| 2 | [Create the four architecture authoring skills](authoring-skills.md) | Deferred | After documentation shape is accepted |
| 3 | [Audit and retire the old architecture catalogs](legacy-architecture-retirement.md) | Deferred | After the new documentation/authoring organization; inventory may begin earlier |
| 4 | [Report invalid loaded data as a service failure](invalid-loaded-entity.md) | Ready | Read the card; can start independently |
| 5 | [Probe readiness on the published health port](deployment-health-port.md) | Ready | Read the card; can start independently |
| 6 | [Revisit the variation-point attach rule](attach-rule.md) | Needs decision | Read the card; satisfy its named decision/start condition |
| 7 | [Select applicable middleware when building the chain](middleware-selection.md) | Needs decision | Read the card; satisfy its named decision/start condition |
| 8 | [Client and Service code organization](client-code-organization.md) | Needs decision | Read the card; satisfy its named decision/start condition |
| 9 | [Review extraction of fixed code into libraries](fixed-code-libraries.md) | Deferred | Read the card; satisfy its named decision/start condition |
| 10 | [Move common development guidance to develop catalogs](develop-guidance-migration.md) | Deferred | Read the card; satisfy its named decision/start condition |
| 11 | [Retire legacy client guidance with the old catalogs](legacy-client-skills.md) | Deferred | Read the card; satisfy its named decision/start condition |
| 12 | [Align legacy .NET test projects with the location ADR](legacy-dotnet-test-location.md) | Deferred | Read the card; satisfy its named decision/start condition |
| 13 | [Align Go API guidance with endpoint-owned routes](go-api-route-guidance.md) | Deferred | Read the card; satisfy its named decision/start condition |
| 14 | [Move implementations before admitting the second kind](second-kind-layout.md) | Deferred | Before adding a second declared kind; not during this single-kind reorganization |

## Completed

| Task | Status | Outcome |
|---|---|---|
| [Qualify .NET service namespaces](dotnet-namespaces.md) | Completed | Read the card outcome and owning ADR |

## Taking a task

Ready means the requirements permit work. Needs decision permits investigation,
with the named architectural fork resolved before dependent implementation.
Deferred names its trigger. Completed preserves the accepted outcome. Check
actual source and consumer references before changing any delivery; examples,
templates, conformance manifests and layout ownership travel together.

```sh
python3 test/check-architecture-backlog.py
python3 library/architecture/agent/design-rethink/check.py
bash test/test.sh
```

Run affected executable examples when source/templates change. Update the card
and queue together, retain evidence and unresolved work, and ask the owner to
review/merge the PR. Do not merge automatically. No implementation is retired
merely because its replacement is listed as planned.
