# Architecture catalog verification

Run from the repository root:

```sh
python3 library/architecture/test/design-rethink/check.py
python3 library/architecture/test/design-rethink/wave-6/check.py
python3 library/architecture/test/check-architecture-backlog.py
python3 library/architecture/test/diagram-conformance/check.py
python3 library/architecture/test/layout-placement/test_placement.py
bash test/test.sh
```

The repository runner includes reference direction, attach, diagram bindings, templates, namespaces, conformance copies, tags, backlog, catalog, authoring, layout ownership and general ADR checks, followed by skill sync. It uses this directory's catalog checks; repository-wide link direction and ADR checks stay in repository test/. The PowerShell entry point runs its documented subset and sync. Structural results do not prove every runtime composition.

## Checks, inputs and generated reports

| Area | Scope and entry point |
|---|---|
| `design-rethink/` | Shared/layer contracts, generated catalog views, authoring and completion traceability; `check.py` runs the main chain |
| `layout-placement/` | Placement declarations, example/template evidence and 18 behavioral tests |
| `diagram-conformance/` | Directory diagram conventions and import resolution; historical parse evidence remains separate |
| `conformance-all/`, `error-shape/`, `dotnet-entities/`, `row-version-external-id/` | Historical migration checks with optional runtime modes where documented |
| `dotnet-namespaces/` | Namespace identity/reference validation and historical inventory; `migrate.py` checks by default, `--write` is an explicit repair mode |
| `attach-rule/` | File-delta inventory and historical investigation evidence; unaccepted alternatives belong to the backlog task |
| `acceptance/` | Final wp-refactoring checkpoint, merged-stage manifest and develop integration findings; unresolved gates remain explicit |
| `reports/service/` | Generated placement evidence and the historical read-only requirement review |
| `legacy-migration/` | Proposed legacy transition inventory, consumer queries and stage-specific freshness/regression checks; see its README before refreshing |
| `refactoring-low-tasks/` | Reviewed migration anchor, before/after artifact dispositions, current validation evidence and migration coverage gate |

Regenerate placement evidence with `python3 library/architecture/test/layout-placement/check.py --write`; it writes `test/reports/service/layout-placement.md`. Regenerate the attach inventory with `python3 library/architecture/test/attach-rule/inventory.py > library/architecture/test/attach-rule/INVENTORY.md`. Regenerate derived skill-consumer inventory with `python3 library/architecture/test/design-rethink/inventory.py`. `design-rethink/wave-3/catalog.py --write` regenerates explanatory model views under docs/service; those outputs are documentation, not reports.

Historical migration anchors, decisions logs and reviews retain their original scope/dates. They are evidence, not current architecture or planning authorities. Current requirements live in owning skills/ADRs and the catalog model; task ownership and package acceptance live in docs/service/backlog. Each new validation report must name scope, commands/results, failures/skips and limitations; no relocation implies a historical check was rerun.

Application tests and shared scenarios shipped in implementation/service examples/templates/conformance stay with those deliverables. The remaining authoring/maintenance tools are inventoried in [agent/README.md](../agent/README.md); capability provenance stays in [the roadmap source](../docs/service/roadmap-source.md). The [before/after inventory](refactoring-low-tasks/after-inventory.json) explains all retained artifacts.

The one-off migration coverage gate, `python3 library/architecture/test/refactoring-low-tasks/check.py`, requires the original baseline commit 74fabb38 in local git history to compare delivered bytes. It is intentionally outside the permanent repository runner so a shallow checkout can run the normal suite.
