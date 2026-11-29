# Service backlog

This is the ordered work plan for the architecture catalog. Goal states why each task exists; effort estimates complexity, while Status and Start condition determine whether work can begin. Task order is not the feature-dependency graph.

## Queue

### 1. Finish the current architecture catalog

Complete and explicitly accept the current library/architecture before starting legacy cleanup. Begin by reviewing the remaining scope against the owner's original requirements; do not infer completion from merged documentation or authoring PRs. Within this phase, an unresolved decision does not block an independent Ready repair, but it never permits jumping to the legacy phase.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 1 | [Review the remaining current-catalog scope](current-architecture-review.md) | Identify required gaps across authoring, docs, spec and stack VP; agree what must be finished | Needs decision | high | Scope report prepared; owner reviews the remaining boundary |
| 2 | [Align current directory diagrams with Mermaid](architecture-diagram-conformance.md) | Remove conflicting text-tree guidance and preserve current layout meaning in treeView diagrams | Ready | high | Owner-selected Mermaid rule; coordinate with placement validation |
| 3 | [Verify aggregate layout ownership and placement](layout-ownership-validation.md) | Detect incompatible path ownership while permitting shared files and alternatives | Ready | high | Recorded layout guarantee; use actual spec/stack evidence |
| 4 | [Give planned work recoverable task context](planned-vp-task-context.md) | Assign contextual task owners and release scope to planned/spec-only and unmapped work | Ready | medium | Documentation work can start; retain unresolved semantics explicitly |
| 5 | [Revisit the variation-point attach rule](attach-rule.md) | Settle how VPs compose shared edits while preserving detection of unintended base changes | Needs decision | high | Review the existing investigation; decide the rule and migration scope |
| 6 | [Select applicable middleware when building the chain](middleware-selection.md) | Decide construction-time selection while preserving ordering and request-dependent checks | Needs decision | high | Coordinate the shared registration contract with the attach decision |
| 7 | [Deliver accepted Go notification/UoW work](go-notification-uow.md) | Implement accepted transaction-participating notifications with explicit release scope | Needs decision | high | Decide current versus later delivery; preserve the accepted behavior |
| 8 | [Report invalid loaded data as a service failure](invalid-loaded-entity.md) | Prevent corrupt stored/upstream data from being reported as a caller validation error | Ready | medium | Can run independently within this phase |
| 9 | [Probe readiness on the published health port](deployment-health-port.md) | Make deployment verification reach the actual management/readiness endpoint | Ready | medium | Can run independently within this phase |
| 10 | [Accept the completed current architecture](current-architecture-acceptance.md) | Verify the agreed end-to-end scope and record owner acceptance before legacy migration | Deferred | high | Required fixes and decisions from the scope review are resolved |

The scope review decides which open proposals and planned VPs belong to this update. A proposal can be explicitly deferred with its rationale and task; no proposal is silently adopted, and no required capability is silently dropped. If more delivery is required, add concrete tasks to this phase before acceptance. Attach/middleware investigation can settle on keeping the current contract; their presence does not authorize a speculative redesign. A narrowly scoped repair to shared guidance required by the current catalog belongs in this phase even if its source is outside library/architecture; it does not authorize wider legacy migration.

### 2. Migrate and clean up legacy skills after acceptance

This entire phase is Deferred until the owner accepts [the completed current architecture](current-architecture-acceptance.md). A prepared audit, an independently Ready cleanup item or a finished authoring task does not bypass that gate. The broad retirement task starts with an inventory/retention plan and spans the narrower migration tasks below; it finishes only after their relevant consumers and replacement guarantees are covered.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 11 | [Audit and retire the old architecture catalogs](legacy-architecture-retirement.md) | Classify old contracts, migrate required consumers and retire only proven replacements | Deferred | high | Current architecture accepted; resume the paused audit/transition plan |
| 12 | [Move common development guidance to develop catalogs](develop-guidance-migration.md) | Give surviving development rules one owner without conflicting instructions | Deferred | medium | Current architecture accepted; agree inventory and per-skill destinations |
| 13 | [Align Go API guidance with endpoint-owned routes](go-api-route-guidance.md) | Stop old route-registration instructions from contradicting the current HTTP VP | Deferred | medium | Current architecture accepted; route-skill ownership and legacy consumers identified |
| 14 | [Align surviving legacy .NET test projects](legacy-dotnet-test-location.md) | Put retained test projects beside production projects with valid build references | Deferred | medium | Current architecture accepted; choose which old artifacts survive retirement |
| 15 | [Retire legacy client guidance](legacy-client-skills.md) | Remove obsolete client/mock instructions after their consumers adopt the new contract | Deferred | medium | Current architecture accepted; all required old client consumers migrated |
| 16 | [Normalize accepted ADR status](normalize-adr-status.md) | Make surviving accepted decisions explicit after migration, preserving historical status | Deferred | low | Legacy transition completed and surviving decisions confirmed accepted |

### 3. Conditional future work

These tasks start on their own triggers and are not automatic prerequisites for the current update or legacy cleanup. The scope review must explicitly promote any required part into phase 1; the absence of a second kind, a reuse consumer or an extraction decision cannot hold the whole catalog open indefinitely.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 17 | [Resolve cross-module Client/Service reuse and provider configuration](client-code-organization.md) | Share adaptation/settings only where actual consumers justify common ownership | Deferred | high | A concrete second module or multiple same-provider clients need the unresolved contract |
| 18 | [Review extraction of fixed code into libraries](fixed-code-libraries.md) | Decide which repeated mechanisms deserve independent packages and migration plans | Deferred | high | Owner confirms the relevant VP set is mature enough |
| 19 | [Move implementations before admitting the second kind](second-kind-layout.md) | Isolate Service and the new family's implementation roots without breaking consumers | Deferred | medium | A justified second kind is actually being admitted |

## Completed

| Task | Goal | Status | effort | Outcome |
|---|---|---|---|---|
| [Create the four architecture authoring skills](authoring-skills.md) | Provide reusable procedures for kind, feature-map, VP-map and VP delivery | Completed | high | Owner merged PR #323; this is one part of the current rework |
| [Organize kind-specific architecture documentation](catalog-documentation.md) | Make capabilities, choices, readiness and task context discoverable | Completed | medium | Owner merged PR #319; maps and documentation shape accepted |
| [Qualify .NET service namespaces](dotnet-namespaces.md) | Remove ambiguous identities and keep project references consistent | Completed | medium | Read the card outcome and owning ADR |
| [Remove artificial Markdown prose wrapping](markdown-line-breaks.md) | Preserve semantic paragraphs without fixed source-width wrapping | Completed | low | Owner merged PR #325; no longer queued |

## Effort

`effort` estimates task complexity and the required agent capability/reasoning level. It is independent of queue priority, readiness, duration and the number of files; revise the estimate when investigation changes the known scope.

- `low`: simple, mechanical work suitable for a lightweight agent.
- `medium`: work requiring a capable agent at the current assistant's level, using medium reasoning effort.
- `high`: work requiring the same class of capable agent as `medium`, with reasoning effort raised above medium.

## Taking a task

Ready means its requirements permit work within the current phase. Needs decision permits investigation, with the named architectural fork resolved before dependent implementation. Deferred names its trigger. Completed preserves the accepted outcome. Respect the phase gate before selecting any lower Ready task; update the card and queue together. Check actual source and consumer references; examples, templates, conformance manifests and layout ownership travel together.

```sh
python3 test/check-architecture-backlog.py
python3 library/architecture/agent/design-rethink/check.py
bash test/test.sh
```

Run affected executable examples when source/templates change. Retain evidence and unresolved work, and ask the owner to review/merge the PR; do not merge automatically. No implementation is retired merely because its replacement is listed as planned.
