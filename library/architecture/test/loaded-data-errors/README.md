# Loaded-data error classification evidence

Owner approved the execution contract by merging PR #348. This independent package implements wp-loaded-data-errors against develop. Its owning PostgreSQL ADR records why reconstruction retains diagnostic text without a kind-bearing cause; no public error kind or domain-constructor rule changes.

## Boundary inventory and dispositions

| Stack / boundary | Disposition |
|---|---|
| Go PostgreSQL and UoW service reconstruction | Replace constructor wrapping with diagnostic text (`%v`); `%w` previously exposed caller-invalid through recursive inspection |
| Go row-version reconstruction | Already removes the constructor kind; retain implementation and add real-row/transport regressions |
| Python PostgreSQL, UoW and row-version reconstruction | Catch constructor rejection and raise an unkinded diagnostic failure `from None` |
| .NET PostgreSQL, UoW and row-version EF materialization | Intercept entity/projected reads, including streaming; remove kind-bearing InnerException, clear partial tracking and preserve cancellation |
| HTTP/gRPC/retry upstream services in all three stacks | Already remove rejected constructor kinds; retain runtime implementation and add real adapter/emulator plus logging/outcome tests |
| Templates | .NET repository fixed-code template repaired with service-namespace placeholders; Go/Python domain-varying services have no corresponding fixed reconstruction template |

## Runtime contract

Real corrupt rows (whitespace and overlong titles) exercise reconstruction. Shared application scenarios bypass constructors to insert a private overlong title, then read it through the real composition root. Go/Python assert HTTP 500 and gRPC INTERNAL with only `internal error` returned; neither private title nor list identity appears in the HTTP response. Existing command logs retain stored-data diagnostic context. Caller-invalid controls still return HTTP 400 / the established invalid kind.

.NET's examples here serve CLI rather than HTTP/gRPC. Real EF/Npgsql materialization is checked across nine read overloads; valid-data cancellation remains cancellation. CLI subprocess scenarios return service-failure exit 1, paired with caller-invalid exit 2 and a stored-data log assertion. The existing CLI contract deliberately prints handler diagnostic text on stderr; this repair preserves it and does not claim CLI text is sanitized. Conflict, not-found, unavailable and caller-invalid scenarios continue to run unchanged.

Invalid upstream item emulators run behind real HTTP/gRPC adapters in each stack, including inherited retry examples. They assert no caller kind, useful command logging and the existing process service-failure outcome (exit 1). The client examples have startup entries, not inbound HTTP/gRPC APIs; no fictional inbound transport is added for them.

## Reproduction

A real PostgreSQL server whose role can create/drop isolated test databases is required. Install the examples' pinned Python dev dependencies into a Python >=3.13 environment; Go and .NET restore their own pinned project dependencies. Use a URL accepted by both pgx and SQLAlchemy/asyncpg (the local run used no sslmode URL query), plus an equivalent Npgsql string:

```sh
export TEST_DATABASE_DSN='postgresql://test-role@127.0.0.1:55439/postgres'
export LOADED_DATA_DOTNET_DSN='Host=127.0.0.1;Port=55439;Username=test-role;Database=postgres'
export LOADED_DATA_PYTHON=/path/to/venv/bin/python
bash library/architecture/test/loaded-data-errors/check.sh
bash test/test.sh
```

The runtime check runs tests and go vet, Python pytest/mypy, and dotnet test for PostgreSQL, UoW, row-version, HTTP client, retry and gRPC client in all three stacks. Missing server/configuration fails rather than skipping.

## Verification and audit — 2026-12-02

The local server is PostgreSQL 18 on isolated loopback port 55439. Runtime fixtures create/drop their own databases; Docker is not used. The final matrix and repository gates are recorded after completion below. Derived decision, layout-placement and consumer-inventory views are refreshed mechanically, without readiness promotion.

Fresh-eyes audits verified the inventory and final propagation. They caught and led to fixes for template placeholders, streaming cancellation, CLI wording and .NET upstream logging/outcome coverage. Final audit reports no remaining blockers; runtime evidence is an independent required gate. The actual changed-path manifest is scope.txt, counted without rename collapsing; the package stays within the 100-path budget. No legacy source is changed.

Final results: `check.sh` exits 0 with all 18 examples passing tests and applicable static checks. PostgreSQL/UoW/row-version Python suites pass 245/277/285 tests; HTTP/retry/gRPC Python suites pass 95/107/93 tests, all with clean mypy. Go tests/vet and all six .NET solution test runs pass, including streaming cancellation and real upstream logger/exit-code regressions. `bash test/test.sh` passes all template/conformance, design, namespace, backlog, placement, ADR and sync gates (817 skills). Diff whitespace checks pass. No database or emulator validation was skipped.
