# Refactoring validation evidence

## Task-context wave — 2026-12-01

Scope: 12 planned VP records, external-ID stack delivery, Common testing and cache-storage gaps. Created 15 focused cards in 12 bounded future packages. Each intent has one owner; readiness remains in catalog.json and was not promoted. Dependency audit preserved TaskBox storage criticality, Inbox → TaskBox, and Outbox → TaskBox AND any supported outbound adapter. Broker delivery is conditional rather than a hard Outbox package dependency.

Passed: backlog checker (39 cards), catalog generator/check, preparation inventory and diff whitespace check. Separate audit compared every intent and feature gap with catalog evidence, package dependencies and release boundaries; no future delivery was added to wp-refactoring.

The full historical design runner exposed existing stale wave-2 inventory and assertions that do not recognize the new Mermaid labels in the .NET layout. Inventory was regenerated. The label assertions will be repaired with the catalog-check relocation; this run does not claim that the full design runner passed.

## Service-root wave — 2026-12-01

Scope: all 5,136 tracked files in the four implementation roots, their repository consumers, registry and admission contract. No second kind registered. The former second-kind trigger and owner override remain in the migration card; the temporary procedure is retired. A source comparison against the pre-migration commit verifies executable/template/scenario bytes are preserved; original CRLF endings were restored where text rewriting had normalized them.

Passed: design runner (shared contracts, stack boundaries, catalog, authoring, layout ownership), 39-card backlog, 39 attach manifests, 53 VP diagram bindings, 242 template/example pairs, 851 conformance copies, repository gates and aism sync (817 skills, two targets). Fixed the existing wave-2 assertion to read imported Mermaid labels as well as page text; architecture meaning is unchanged.

Runtime: Go base `go test ./...` passed; .NET base `dotnet test Todo.slnx --filter 'Category!=status/todo&Category!=status/broken'` passed; Python base pytest passed 52 tests using an isolated /tmp virtual environment because the host interpreter lacked pytest. These baseline runs are smoke checks for the relocation, not a claim that every optional runtime/database combination was rerun. Templates, project files and runtime sources remain byte-identical.

Separate audit checked all old-root consumers, dynamic stack paths, registration, exported kind admission and deletion of active temporary-transition instructions. Historical root names in the before-inventory are retained as baseline evidence.
