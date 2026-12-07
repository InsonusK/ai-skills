# Service backlog

A workpackage is a bounded result that can be reviewed, verified and merged into develop as a unit. It owns its tasks and acceptance criteria; unrelated workpackages do not have to finish first. A task PR or stage PR can still target its package branch, while the completed workpackage is reviewed against develop. The owner performs every merge.

The owner accepted wp-refactoring and merged rethink-architecture-design into develop in PR #310. Service implementations now use implementation/service without admitting a second kind. Catalog validation tooling and reports use library/architecture/test; explanatory architecture documentation remains under docs, with procedures under authoring and decisions in their owning skills. Runtime evolution and legacy cleanup belong to their separate workpackages. Future workpackages start on their own branches from develop after their declared dependencies have merged; this change does not create those branches or start their work.

## Workpackages

[planned-deliveries.json](planned-deliveries.json) assigns one task to every planned/spec-only delivery intent and records Common/cache gap dispositions; it carries no readiness state.

[workpackages.json](workpackages.json) owns task membership, dependencies and completion criteria. The order below is a recommended selection order, not a dependency chain. In particular, legacy migration depends on refactoring, not on finishing every future enhancement.

| Workpackage | Result that can be merged | Dependencies / trigger |
|---|---|---|
| [wp-refactoring](#wp-refactoring) | Finish the agreed catalog organization, documentation and authoring contracts without adding new runtime capabilities. | Completed; owner accepted the result and merged PR #310 into develop. |
| [wp-loaded-data-errors](#wp-loaded-data-errors) | Report rejected stored/upstream data as service failure while preserving caller validation semantics. | Completed; owner accepted the result and merged PR #352 into develop. |
| [wp-health-verification](#wp-health-verification) | Make deployment guides reach readiness on the configured management or shared port. | Completed; owner accepted the result and merged PR #349 into develop. |
| [wp-mermaid-validation](#wp-mermaid-validation) | Ship a portable skill-validation script and run its repository adapter as a permanent diagram check. | Completed; owner accepted the result and merged PR #351 into develop. |
| [wp-legacy-migration](#wp-legacy-migration) | Migrate the agreed retained contracts and consumers, then retire only verified redundant sources. | wp-refactoring; Refactoring merged; agree retained/migrated scope and published-path compatibility before changing old sources. |
| [wp-composition](#wp-composition) | Settle and implement only the adopted shared-edit and applicability-selection changes. | wp-refactoring; Refactoring merged; owner selects the bounded composition/selection change from existing proposals. |
| [wp-go-notifications](#wp-go-notifications) | Implement the already accepted notification dispatch behavior participating in command UoW. | wp-refactoring; Refactoring merged; schedule this accepted capability and settle its dispatch details using the active registration contract. |
| [wp-client-service-reuse](#wp-client-service-reuse) | Define reusable adaptation/configuration for a demonstrated set of real consumers. | wp-refactoring; Refactoring merged and a concrete second module or multiple provider clients trigger the question. |
| [wp-library-extraction-review](#wp-library-extraction-review) | Produce a bounded accepted/rejected/deferred extraction plan for mature mechanisms. | wp-refactoring; Refactoring merged and the owner confirms the relevant VP set is mature enough. |
| [wp-table-metadata](#wp-table-metadata) | Deliver table identity and timestamp metadata. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-sqlite](#wp-sqlite) | Deliver SQLite persistence. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-request-idempotency](#wp-request-idempotency) | Deliver stored-answer request idempotency. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-taskbox](#wp-taskbox) | Deliver deferred task execution. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-inbox](#wp-inbox) | Deliver inbox processing. | wp-refactoring, wp-taskbox; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-outbox](#wp-outbox) | Deliver buffered outbound dispatch. | wp-refactoring, wp-taskbox; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-broker-input](#wp-broker-input) | Deliver Kafka and RabbitMQ input adapters. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-broker-output](#wp-broker-output) | Deliver Kafka and RabbitMQ output adapters. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-external-data-cache](#wp-external-data-cache) | Deliver external API result caching. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-metrics](#wp-metrics) | Deliver application metrics. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-common-conformance](#wp-common-conformance) | Deliver the Common test conformance bundle. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |
| [wp-cache-storage](#wp-cache-storage) | Select and deliver cache storage. | wp-refactoring; Refactoring merged; owner selects this bounded capability release and resolves its named open contracts. |

## Queue

Each active task appears exactly once under its owning workpackage. Order is task-selection guidance, not proof that its start condition is satisfied. A package must meet its own completion criteria before its PR is ready for develop; an unresolved proposal in another package does not block it. A newly discovered regression caused by this refactoring belongs to wp-refactoring even if a similar pre-existing defect is scheduled elsewhere.

### wp-refactoring

**Complete the architecture catalog refactoring.** Finish the agreed catalog organization, documentation and authoring contracts without adding new runtime capabilities.

Start: Current workpackage on rethink-architecture-design; complete the reviewed refactoring scope.

Complete when: Its required task results are verified, Service implementations use per-kind roots, catalog tests and reports are separated from explanatory documentation, diagrams and placement checks agree with existing contracts, planned work has task context, and the owner accepts the refactoring result. The completed package targets develop.

**Completed:** the owner merged [PR #310](https://github.com/InsonusK/ai-skills/pull/310) and confirmed final acceptance. No tasks remain in this workpackage; see the [completed acceptance task](current-architecture-acceptance.md).

### wp-loaded-data-errors

**Correct loaded-data error classification.** Report rejected stored/upstream data as service failure while preserving caller validation semantics.

Start: Refactoring merged; reproduce confirmed Go/Python paths and inspect other stacks.

Complete when: The scoped reconstruction paths and dependent templates/examples pass boundary and runtime checks with sanitized responses and useful diagnostics. The completed package targets develop.

**Completed:** the owner accepted this workpackage and merged [PR #352](https://github.com/InsonusK/ai-skills/pull/352) into develop. No tasks remain; see the [completed task](invalid-loaded-entity.md).

### wp-health-verification

**Correct deployment readiness verification.** Make deployment guides reach readiness on the configured management or shared port.

Start: Refactoring merged; inspect the four existing deployment modes.

Complete when: Separate-port and shared-port commands match published/forwarded ports and the documented validation passes. The completed package targets develop.

**Completed:** the owner accepted this workpackage and merged [PR #349](https://github.com/InsonusK/ai-skills/pull/349) into develop. No tasks remain; see the [completed task](deployment-health-port.md).

### wp-mermaid-validation

**Make Mermaid skill validation reusable and permanent.** Ship a portable skill-validation script and run its repository adapter as a permanent diagram check.

Start: Refactoring merged into develop; take this separately without blocking PR #310.

Complete when: The Mermaid skill ships its reusable validator, the former migration harness is a general repository adapter, and test/test.sh runs it with reproducible dependencies and meaningful failure diagnostics. The completed package targets develop.

**Completed:** the owner accepted this workpackage and merged [PR #351](https://github.com/InsonusK/ai-skills/pull/351) into develop. No tasks remain; see the [completed task](mermaid-skill-validation.md).

### wp-legacy-migration

**Migrate and retire legacy guidance.** Migrate the agreed retained contracts and consumers, then retire only verified redundant sources.

Start: Refactoring merged; agree retained/migrated scope and published-path compatibility before changing old sources.

Complete when: The agreed inventory has explicit dispositions, affected consumers and deliveries are checked, required removals are justified, surviving ADR metadata is normalized, and retained external families do not require fictitious replacements. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 1 | [Audit and retire the old architecture catalogs](legacy-architecture-retirement.md) | Classify old contracts, migrate required consumers and retire only proven replacements | Needs decision | high | Cache/logging/concurrency preparations accepted (#361/#363/#370); execute accepted groups now, starting with cache ideas extracted into draft and deletion of processed descriptions; registry transfer and remaining mixed descriptions still pending |
| 2 | [Move common development guidance to develop catalogs](develop-guidance-migration.md) | Give surviving development rules one owner without conflicting instructions | Needs decision | medium | Refactoring gate met; logging preparation accepted (#363/#366/#369); required registry transfer and selected control disposition remain pending before deletion; other sources remain open |
| 3 | [Align Go API guidance with endpoint-owned routes](go-api-route-guidance.md) | Stop old route-registration instructions from contradicting the current HTTP VP | Deferred | low | After wp-refactoring merges to develop; route-skill ownership and legacy consumers identified |
| 4 | [Align surviving legacy .NET test projects](legacy-dotnet-test-location.md) | Put retained test projects beside production projects with valid build references | Deferred | low | After wp-refactoring merges to develop; choose which old artifacts survive retirement |
| 5 | [Retire legacy client guidance](legacy-client-skills.md) | Remove obsolete client/mock instructions after their consumers adopt the new contract | Deferred | medium | After wp-refactoring merges to develop; all required old client consumers migrated |
| 6 | [Normalize accepted ADR status](normalize-adr-status.md) | Make surviving accepted decisions explicit after migration, preserving historical status | Deferred | low | After wp-refactoring merges to develop; legacy workpackage transition completed and surviving decisions confirmed accepted |

### wp-composition

**Evolve VP composition and middleware selection.** Settle and implement only the adopted shared-edit and applicability-selection changes.

Start: Refactoring merged; owner selects the bounded composition/selection change from existing proposals.

Complete when: Both proposals have explicit dispositions; adopted behavior is propagated and tested, and rejected/deferred options do not leave an ambiguous active contract. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 7 | [Revisit the variation-point attach rule](attach-rule.md) | Settle how VPs compose shared edits while preserving detection of unintended base changes | Needs decision | high | Refactoring merged; agree the composition workpackage scope |
| 8 | [Select applicable middleware when building the chain](middleware-selection.md) | Decide construction-time selection while preserving ordering and request-dependent checks | Needs decision | high | Within wp-composition; coordinate the active attach/registration contract |

### wp-go-notifications

**Deliver Go in-process notifications.** Implement the already accepted notification dispatch behavior participating in command UoW.

Start: Refactoring merged; schedule this accepted capability and settle its dispatch details using the active registration contract.

Complete when: Notification dispatch, ordering/failure/cancellation and transaction participation are implemented and verified in the owning Go/spec/template/example scope. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 9 | [Deliver accepted Go notification/UoW work](go-notification-uow.md) | Implement accepted transaction-participating notifications with explicit release scope | Deferred | high | Refactoring merged; schedule the accepted notification workpackage |

### wp-client-service-reuse

**Resolve concrete cross-module adaptation and provider settings.** Define reusable adaptation/configuration for a demonstrated set of real consumers.

Start: Refactoring merged and a concrete second module or multiple provider clients trigger the question.

Complete when: The bounded consumer/configuration case has an accepted contract and verified examples without changing settled Client/Service responsibilities. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 10 | [Resolve cross-module Client/Service reuse and provider configuration](client-code-organization.md) | Share adaptation/settings only where actual consumers justify common ownership | Deferred | high | Refactoring merged and a concrete reuse/settings consumer exists |

### wp-library-extraction-review

**Review fixed-code library boundaries.** Produce a bounded accepted/rejected/deferred extraction plan for mature mechanisms.

Start: Refactoring merged and the owner confirms the relevant VP set is mature enough.

Complete when: Candidate decisions and consumer/build proofs required by the review are recorded; accepted implementations get separate scoped workpackages rather than implicit publication. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 11 | [Review extraction of fixed code into libraries](fixed-code-libraries.md) | Decide which repeated mechanisms deserve independent packages and migration plans | Deferred | high | Refactoring merged; owner confirms VP maturity for this review |

### wp-table-metadata

**Deliver table identity and timestamp metadata.** Deliver table identity and timestamp metadata.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 12 | [Caller-assigned identity](external-id-stack-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |
| 13 | [Edit timestamps](edit-timestamp-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-sqlite

**Deliver SQLite persistence.** Deliver SQLite persistence.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 14 | [SQLite persistence](sqlite-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-request-idempotency

**Deliver stored-answer request idempotency.** Deliver stored-answer request idempotency.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 15 | [Stored-answer idempotency](idempotency-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-taskbox

**Deliver deferred task execution.** Deliver deferred task execution.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 16 | [TaskBox](taskbox-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-inbox

**Deliver inbox processing.** Deliver inbox processing.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 17 | [Inbox](inbox-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring, wp-taskbox merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-outbox

**Deliver buffered outbound dispatch.** Deliver buffered outbound dispatch.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 18 | [Outbox](outbox-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring, wp-taskbox merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-broker-input

**Deliver Kafka and RabbitMQ input adapters.** Deliver Kafka and RabbitMQ input adapters.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 19 | [Kafka listener](kafka-listener-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |
| 20 | [RabbitMQ listener](rabbitmq-listener-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-broker-output

**Deliver Kafka and RabbitMQ output adapters.** Deliver Kafka and RabbitMQ output adapters.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 21 | [Kafka producer](kafka-producer-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |
| 22 | [RabbitMQ producer](rabbitmq-producer-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-external-data-cache

**Deliver external API result caching.** Deliver external API result caching.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 23 | [External data cache](cache-data-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-metrics

**Deliver application metrics.** Deliver application metrics.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 24 | [Management metrics](metrics-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-common-conformance

**Deliver the Common test conformance bundle.** Deliver the Common test conformance bundle.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 25 | [Deliver the Common test conformance bundle](common-conformance-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

### wp-cache-storage

**Select and deliver cache storage.** Select and deliver cache storage.

Start: Refactoring merged; owner selects this bounded capability release and resolves its named open contracts.

Complete when: Its selected spec/stack release has accepted contracts, verified examples/templates and explicit dispositions for omitted variants; readiness reflects only reviewed evidence. The completed package targets develop.

| Order | Task | Goal | Status | effort | Start condition |
|---|---|---|---|---|---|
| 26 | [Select and deliver cache storage](cache-storage-delivery.md) | Deliver the selected bounded spec/stack release | Deferred | high | After wp-refactoring merge; owner selects bounded spec/stack release and accepts open contracts before implementation. |

## Completed

Completed tasks retain their workpackage membership in the registry and the card link. Completing one task does not close its whole workpackage.

| Task | Goal | Status | effort | Outcome |
|---|---|---|---|---|
| [Report invalid loaded data as a service failure](invalid-loaded-entity.md) | Prevent corrupt stored/upstream data from being reported as a caller validation error | Completed | low | Reconstruction errors corrected in Go/Python/.NET; 18-example real PostgreSQL, transport, emulator and static-check matrix passes; existing CLI diagnostics preserved. Owner accepted and merged [PR #352](https://github.com/InsonusK/ai-skills/pull/352) into develop. |
| [Probe readiness on the published health port](deployment-health-port.md) | Make deployment verification reach the actual management/readiness endpoint | Completed | low | Four guides verify readiness privately on the configured health listener; eight port fixtures, Helm render/lint and repository checks pass; security rationale recorded. Owner accepted and merged [PR #349](https://github.com/InsonusK/ai-skills/pull/349) into develop. |
| [Make Mermaid validation reusable and permanent](mermaid-skill-validation.md) | Add a skill-owned validator, generalize the migration adapter and run it in test/test.sh | Completed | low | Portable skill-owned validator, permanent adapter and runner/CI wiring delivered; 157 diagrams and regression fixtures pass; PR #353 adds Windows CRLF support and user confirmation for automation integration. Owner accepted and merged [PR #351](https://github.com/InsonusK/ai-skills/pull/351) into develop. |
| [Accept the completed catalog refactoring](current-architecture-acceptance.md) | Verify this workpackage and authorize its PR to develop | Completed | medium | Owner merged PR #310 into develop and explicitly confirmed closure on 2026-12-02; wp-refactoring is complete. |
| [Separate catalog tests and reports from documentation](architecture-test-separation.md) | Put catalog verification and its reports under architecture/test; keep docs explanatory | Completed | low | Catalog checks, fixtures and reports moved to architecture/test with 72 explicit artifact dispositions; mixed planning/requirements split to owning cards, maintenance tools documented separately. Relocated and repository checks pass; Owner merged PR #334 with stage PR #335. |
| [Move Service implementations to per-kind roots](second-kind-layout.md) | Apply implementation/service roots now and retire the temporary transition instruction | Completed | low | Service spec and Go/.NET/Python roots migrated to implementation/service; registry remains Service-only, consumers repaired and temporary transition retired. Structural, sync and baseline runtime checks pass; Owner merged PR #334 with stage PR #335. |
| [Give planned work recoverable task context](planned-vp-task-context.md) | Assign contextual task owners and release scope to planned/spec-only and unmapped work | Completed | low | 13 delivery intents have unique task owners; Common testing and cache-storage gaps have explicit dispositions in 12 bounded future packages. Readiness unchanged; Owner merged PR #334 with stage PR #335. |
| [Align current directory diagrams with Mermaid](architecture-diagram-conformance.md) | Remove conflicting text-tree guidance and preserve current layout meaning in treeView diagrams | Completed | low | Contracts reconciled and all 41 catalog trees converted to configured treeView-beta diagrams; Owner merged PR #331; graphical MPE review remains in final acceptance |
| [Review the remaining current-catalog scope](current-architecture-review.md) | Identify required gaps across authoring, docs, spec and stack VP; agree what must be finished | Completed | medium | Owner accepted review/package boundaries in PR #328/#329 |
| [Verify aggregate layout ownership and placement](layout-ownership-validation.md) | Detect incompatible path ownership while permitting shared files and alternatives | Completed | high | Gate and 18 behavioral tests delivered; independent review passed |
| [Create the four architecture authoring skills](authoring-skills.md) | Provide reusable procedures for kind, feature-map, VP-map and VP delivery | Completed | high | Owner merged PR #323; this is one part of the current rework |
| [Organize kind-specific architecture documentation](catalog-documentation.md) | Make capabilities, choices, readiness and task context discoverable | Completed | medium | Owner merged PR #319; maps and documentation shape accepted |
| [Qualify .NET service namespaces](dotnet-namespaces.md) | Remove ambiguous identities and keep project references consistent | Completed | low | Read the card outcome and owning ADR |
| [Remove artificial Markdown prose wrapping](markdown-line-breaks.md) | Preserve semantic paragraphs without fixed source-width wrapping | Completed | low | Owner merged PR #325; no longer queued |

## Effort

Effort estimates complexity and required agent capability, independently of priority, assignment or file count.

- `low`: bounded work with settled requirements and architecture, suitable for the owner's Kimi 3.5 executor; this includes ordinary coding, diagnosis, migrations, documentation and tests, not only trivial substitutions.
- `medium`: work requiring architectural judgment, resolution of incomplete contracts or difficult implementation reasoning beyond established patterns, suitable for a strong general-purpose agent at medium reasoning effort.
- `high`: work requiring the same strong agent with reasoning above medium because of interacting architectural choices or difficult cross-contract consistency.

Rate the decisions still needed, not the model's price, task length, language count or volume of validation. A large mechanical migration can be low after its mapping and compatibility policy are agreed. A short change that chooses a new responsibility boundary is not low. If a supposedly bounded task uncovers an unresolved architectural choice, record that question and revise/split the scope rather than silently making it under the low estimate. Completed rows use the same rubric; changing their estimate does not reopen completed work.

The diagram conversion is low effort and reserved by the owner for another model. Assignment does not change the task's acceptance criteria.

## Taking a task

Choose the workpackage first, check its dependencies and bounded scope, then select an available task. Ready means its task requirements permit work; Deferred names a trigger; Needs decision permits investigation before adopting a change; Completed preserves the result. Respect owner assignments. Do not expand a package to absorb every known defect or future VP.

For future planned VPs, create bounded workpackages by deliverable capability and requested spec/stack scope; do not create an endless “all future development” package. Record actual dependency groups and move a task between packages only with an explicit scope change and one maintained owner.

```sh
python3 library/architecture/test/check-architecture-backlog.py
python3 library/architecture/test/design-rethink/check.py
bash test/test.sh
```

Run affected runtime checks for delivered code changes. Validate the package as a whole, retain explicit remaining work in its own package, and give the owner the PR into develop when that package is complete. Stage/review PRs remain isolated into their parent branches; agents never merge automatically. No legacy removal is authorized by a planned replacement or a completed refactoring task alone.
