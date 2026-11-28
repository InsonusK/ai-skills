# Service backlog

This is the task index and recommended execution order for the current Service catalog. Order is a work plan, not the feature-dependency graph. A Deferred or Needs decision item does not block independent Ready work below it; start only when its condition is satisfied. Each card records origin, scope, prerequisites, expected result, validation and unresolved decisions.

## Queue

| Order | Task | Status | effort | Start condition |
|---|---|---|---|---|
| 1 | [Remove artificial Markdown prose wrapping](markdown-line-breaks.md) | Ready | low | Follow-up cleanup; current prose is not reformatted in PR #319 |
| 2 | [Audit and retire the old architecture catalogs](legacy-architecture-retirement.md) | Deferred | high | After the new documentation/authoring organization; inventory may begin earlier |
| 3 | [Normalize accepted ADR status after the architecture transition](normalize-adr-status.md) | Deferred | low | After legacy migration finishes and only confirmed accepted ADRs remain active |
| 4 | [Report invalid loaded data as a service failure](invalid-loaded-entity.md) | Ready | medium | Read the card; can start independently |
| 5 | [Probe readiness on the published health port](deployment-health-port.md) | Ready | medium | Read the card; can start independently |
| 6 | [Revisit the variation-point attach rule](attach-rule.md) | Needs decision | high | Read the card; satisfy its named decision/start condition |
| 7 | [Select applicable middleware when building the chain](middleware-selection.md) | Needs decision | high | Read the card; satisfy its named decision/start condition |
| 8 | [Client and Service code organization](client-code-organization.md) | Needs decision | high | Read the card; satisfy its named decision/start condition |
| 9 | [Review extraction of fixed code into libraries](fixed-code-libraries.md) | Deferred | high | Read the card; satisfy its named decision/start condition |
| 10 | [Move common development guidance to develop catalogs](develop-guidance-migration.md) | Deferred | medium | Read the card; satisfy its named decision/start condition |
| 11 | [Retire legacy client guidance with the old catalogs](legacy-client-skills.md) | Deferred | medium | Read the card; satisfy its named decision/start condition |
| 12 | [Align legacy .NET test projects with the location ADR](legacy-dotnet-test-location.md) | Deferred | medium | Read the card; satisfy its named decision/start condition |
| 13 | [Align Go API guidance with endpoint-owned routes](go-api-route-guidance.md) | Deferred | medium | Read the card; satisfy its named decision/start condition |
| 14 | [Move implementations before admitting the second kind](second-kind-layout.md) | Deferred | medium | Before adding a second declared kind; not during this single-kind reorganization |

## Completed

| Task | Status | effort | Outcome |
|---|---|---|---|
| [Create the four architecture authoring skills](authoring-skills.md) | Completed | high | Four procedures delivered and validated in stage 4; owner review pending |
| [Organize kind-specific architecture documentation](catalog-documentation.md) | Completed | medium | Owner merged PR #319; maps and queue shape accepted |
| [Qualify .NET service namespaces](dotnet-namespaces.md) | Completed | medium | Read the card outcome and owning ADR |
| [Remove artificial Markdown prose wrapping](markdown-line-breaks.md) | Completed | low | Read the card outcome and mechanical invariant check |

## Effort

`effort` estimates task complexity and the required agent capability/reasoning level. It is independent of queue priority, readiness, duration and the number of files; revise the estimate when investigation changes the known scope.

- `low`: simple, mechanical work suitable for a lightweight agent.
- `medium`: work requiring a capable agent at the current assistant's level, using medium reasoning effort.
- `high`: work requiring the same class of capable agent as `medium`, with reasoning effort raised above medium.

## Taking a task

Ready means the requirements permit work. Needs decision permits investigation, with the named architectural fork resolved before dependent implementation. Deferred names its trigger. Completed preserves the accepted outcome. Check actual source and consumer references before changing any delivery; examples, templates, conformance manifests and layout ownership travel together.

```sh
python3 test/check-architecture-backlog.py
python3 library/architecture/agent/design-rethink/check.py
bash test/test.sh
```

Run affected executable examples when source/templates change. Update the card and queue together, retain evidence and unresolved work, and ask the owner to review/merge the PR. Do not merge automatically. No implementation is retired merely because its replacement is listed as planned.
