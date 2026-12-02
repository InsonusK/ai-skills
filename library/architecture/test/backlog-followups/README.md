# Service backlog follow-ups: execution contract

Status: scope prepared; awaiting owner review of this anchor before bulk implementation.

Base: develop at 540640d3. Refactoring PR #310 is present in develop (merge fb567528), satisfying the three cards' merge trigger. The old acceptance card still says Ready; this follow-up does not rewrite historical acceptance evidence or claim graphical review occurred.

## Review boundaries and artifacts

Each selected workpackage remains independently reviewable and targets develop. No implementation stage depends on another selected package. Agents do not merge any PR. Each package uses its own worktree and branch; if discovery requires dependent stages, each stage gets a branch and PR into its package branch, with owner merge before dependent work.

| Package / source card | Existing artifacts to modify | New artifacts | Review budget |
|---|---|---|---|
| [wp-loaded-data-errors](../../docs/service/backlog/invalid-loaded-entity.md) | Confirmed Go/Python reconstruction services; affected templates, inherited examples and owning guidance; only .NET paths proven defective by inspection; shared conformance scenarios and package card/index | Boundary regression tests, diagnostic/transport evidence, owning ADRs where a decision changes | At most 100 changed paths; split by independently valid stack if exceeded |
| [wp-health-verification](../../docs/service/backlog/deployment-health-port.md) | Four deployment guides and only required publication/forwarding templates under library/devops/core/devops-service-deploy.skill; placeholder documentation if changed; package card/index | Render/port checks and command-fixture evidence | At most 30 changed paths |
| [wp-mermaid-validation](../../docs/service/backlog/mermaid-skill-validation.md) | Mermaid skill and all relocation consumers; treeview-migration adapter/entry points; test/test.sh; architecture shared-check callers; package card/index | Skill-owned portable validator and locked dependencies; permanent test/mermaid adapter, independent fixtures and test report | At most 150 changed paths, counting relocation as deletion plus addition |

These are artifact families, not permission to change every file in them. Each implementation report must list its actual changed paths and dispositions for inspected unchanged stacks/consumers. No existing artifact is copied unchanged as a new authority. Preserved migration STATUS evidence remains historical. Reusable tooling belongs to its library skill; repository adapters and reports belong to test areas. No generated skills are edited.

## Invariants

1. Loaded stored/upstream values rejected by a constructor produce existing service-failure outcomes: HTTP 500, gRPC INTERNAL where served, and existing CLI failure. Responses disclose no rejected value or driver details. Logs preserve useful source/context diagnostics. Recursive cause/kind inspection must not recover caller-invalid from this failure. Direct caller-invalid, conflict, not-found and unavailable behavior remain unchanged; no new public error kind is introduced.
2. Inventory database and HTTP/gRPC reconstruction in Go, Python and .NET before choosing repairs. Propagate confirmed fixes into owning templates and inherited examples. A stack without a defect gets recorded evidence, not a speculative code change.
3. A host readiness URL must reach a published or explicitly forwarded local port. Verify both API 8080 / health 8081 and shared 8080 for Kubernetes, Helm, Compose and Stack. Container health ports, host publications and local forwards remain distinct. Management ports are not publicly exposed by default; liveness/readiness semantics remain intact.
4. Mermaid validation is portable outside this repository. Syntax, real imports, required treeView configuration, supported size rules and sequence conventions have positive and negative tests. Illustrative imports inside example fences are not filesystem dependencies. Unsupported checks are reported explicitly rather than passed silently.
5. The repository adapter selects stable active source scope (standalone .mmd and inline Mermaid), excludes frozen legacy catalogs explicitly and never uses origin/develop or a migration diff. Shared syntax/config/import rules have one skill-owned implementation; architecture participant/path/ownership checks retain their owners.
6. test/test.sh executes the permanent adapter and propagates failure, including missing dependencies and broken in-scope diagrams. Dependencies are locked; headless setup includes the Option constructor. Parsing is not graphical Markdown Preview Enhanced review or proof of architecture correctness.
7. Skill relocation uses Human Dir conventions and repairs all consumers in the same valid stage. Library files never link repository-only skills or adapters. Scope excludes legacy cleanup, new VPs and changes to readiness claims unrelated to these repairs.

## Mechanical and runtime gates

Before committing each implementation wave, run its focused regression checks, applicable template/conformance checks and a deliberately separate conformance audit against these invariants. Record exact commands, outcomes, changed-path count and any unavailable environment in the owning test report. Do not mark a package complete with required runtime evidence missing.

Common checks:

```sh
python3 library/architecture/test/check-architecture-backlog.py
python3 library/architecture/test/design-rethink/check.py
bash test/check-link-direction.sh
bash test/test.sh
```

Loaded-data checks exercise corrupt rows against real PostgreSQL and invalid upstream emulator data, together with caller-invalid controls; assert sanitized transport results and useful logs, then run affected examples' tests/type checks. Health checks render all eight mode/port combinations and exercise representative commands against local fixtures, naming unexercised real deployments. Mermaid checks run the portable validator against an independent consumer fixture, run the adapter without origin/develop, and prove a broken in-scope diagram fails the common runner before restoring valid input.

Current environment inspection finds gh, aism, Go, .NET and Node; docker is absent from PATH. Establish an available real PostgreSQL endpoint or local server during the loaded-data package; no fixture-only substitution can satisfy that database gate.

## Decisions and review manifest

- 2026-12-02: Keep the three requested packages independent as required by their cards; this anchor is a planning-only review, not an aggregate runtime release.
- 2026-12-02: Reuse existing service-failure classification; choose concrete wrappers only after per-stack cause traversal and logging inspection.
- 2026-12-02: Prefer local/private reachability for management health; no new public exposure policy is adopted.
- 2026-12-02: Deliver Mermaid fixed code as a skill-owned script with locked runtime dependencies, not a new published library.
- No architectural fork is currently open. A conflicting contract or an uncheckable rule discovered during implementation must be recorded with its exact limitation before changing scope.

| Review | State | Evidence |
|---|---|---|
| Execution anchor | Prepared for owner review | This file; source cards; develop merge ancestry |
| Loaded-data implementation | Not started | Required: focused runtime report, checks, audit, package PR |
| Health implementation | Not started | Required: rendered matrix, fixture commands, checks, audit, package PR |
| Mermaid implementation | Not started | Required: portable/negative tests, runner failure proof, checks, audit, package PR |
