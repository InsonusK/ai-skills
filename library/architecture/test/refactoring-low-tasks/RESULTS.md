# Refactoring validation evidence

## Task-context wave — 2026-12-01

Scope: 12 planned VP records, external-ID stack delivery, Common testing and cache-storage gaps. Created 15 focused cards in 12 bounded future packages. Each intent has one owner; readiness remains in catalog.json and was not promoted. Dependency audit preserved TaskBox storage criticality, Inbox → TaskBox, and Outbox → TaskBox AND any supported outbound adapter. Broker delivery is conditional rather than a hard Outbox package dependency.

Passed: backlog checker (39 cards), catalog generator/check, preparation inventory and diff whitespace check. Separate audit compared every intent and feature gap with catalog evidence, package dependencies and release boundaries; no future delivery was added to wp-refactoring.

The full historical design runner exposed existing stale wave-2 inventory and assertions that do not recognize the new Mermaid labels in the .NET layout. Inventory was regenerated. The label assertions will be repaired with the catalog-check relocation; this run does not claim that the full design runner passed.

## Service-root wave — 2026-12-01

Scope: all 5,136 tracked files in the four implementation roots, their repository consumers, registry and admission contract. No second kind registered. The former second-kind trigger and owner override remain in the migration card; the temporary procedure is retired. A source comparison against the pre-migration commit found source-path comments updated in some shared scenarios. Executable contents and scenario steps are preserved; migration coverage checks compare allowed path-reference substitutions explicitly.

Passed: design runner (shared contracts, stack boundaries, catalog, authoring, layout ownership), 39-card backlog, 39 attach manifests, 53 VP diagram bindings, 242 template/example pairs, 851 conformance copies, repository gates and aism sync (817 skills, two targets). Fixed the existing wave-2 assertion to read imported Mermaid labels as well as page text; architecture meaning is unchanged.

Runtime: Go base `go test ./...` passed; .NET base `dotnet test Todo.slnx --filter 'Category!=status/todo&Category!=status/broken'` passed; Python base pytest passed 52 tests using an isolated /tmp virtual environment because the host interpreter lacked pytest. These baseline runs are smoke checks for the relocation, not a claim that every optional runtime/database combination was rerun. Templates, project files and runtime code remain byte-identical; some scenario comments name the relocated spec source.

Separate audit checked all old-root consumers, dynamic stack paths, registration, exported kind admission and deletion of active temporary-transition instructions. Historical root names in the before-inventory are retained as baseline evidence.

## Test/report separation wave — 2026-12-01

Scope: all 64 baseline agent artifacts, the two documentation reports and six repository-level catalog checks have 72 explicit before/after dispositions. The rest of the original docs, authoring procedures, architecture diagram and application deliverables have retained-group dispositions. Ten asset-writing/formatting tools remain in agent with documented purpose. Historical roadmap provenance moves to docs/service because it explains capability origins rather than recording a verification run. The namespace checker moves to test, including its explicit optional repair mode.

Mixed documents were split: final release requirements and remaining graphical review belong to the acceptance card; unaccepted attach alternatives and migration proposals belong to its task card. Historical evidence remains in test with original checkpoint scope and limitations. The placement generator now writes test/reports/service/layout-placement.md. Repository shell/PowerShell entry points and Makefile targets use final paths.

Passed from relocated entry points: design chain, 14-item completion traceability, 39-card backlog, diagram convention check, 18 placement behavioral tests, conformance-all, error-shape, row-version --full and .NET entity-chain checks. The latter exposed an old assumption that fixed templates contain no namespace placeholder; the checker now fills the published service namespace consistently with the existing template gate. No template/runtime behavior was changed.

The final migration gate verifies 72 unique artifact dispositions, 4,783 delivered assets with only source-reference substitutions allowed, preserved kind/readiness semantics, and navigation across 99 documentation/report pages. A separate audit checks retained baseline documentation, tool syntax and absence of stale moved-file consumers. The full repository entry point additionally checks link direction, attach, template/conformance parity, namespaces, tags, catalog, authoring, layout, ADRs and sync. Runtime smoke evidence is in the Service-root wave above; no optional database/runtime matrix or graphical MPE preview is claimed. Final package acceptance remains with its separate owner task.
