# Legacy migration audit

The [review anchor](../../docs/legacy-architecture.md) owns the proposed execution invariants and decisions; [STATUS.md](STATUS.md) owns this stage's evidence and review manifest. The existing backlog cards own requirements and acceptance. No source relocation or removal is performed by these tools.

Run from the repository root:

```sh
python3 library/architecture/test/legacy-migration/audit.py
python3 library/architecture/test/legacy-migration/test_audit.py
python3 library/architecture/test/legacy-migration/check_cache_retirement.py
python3 library/architecture/test/legacy-migration/audit.py --unit library/common-workflow/develop/api-develop-in-go.skill/api-develop-in-go.skill.md
python3 library/architecture/test/legacy-migration/audit.py --consumers library/common-workflow/architecture
```

`--write` refreshes the snapshots after a reviewed source/consumer change; inspect the resulting diff. `--export` writes the complete expanded ownership/disposition/reference model to stdout. Query modes rebuild and validate the model but do not claim snapshot freshness; the default command checks freshness. Only tracked files are inventoried; add new source files to the index before refreshing.

The [development map](development-map.json) is curated: it must cover exactly the seven old development skill entry points. Other dispositions are generated proposals from root/unit ownership rules in audit.py, not individually accepted migration decisions. Every source file belongs to one skill directory or support bundle. Archived/history assets can have a preservation disposition within an otherwise active owner. A `history-or-audit-tooling` reference role covers validation evidence and scripts; inspect a script before treating its reference as inactive.

The `legacy-audit-v2` snapshot consists of [inventory.json](inventory.json), ordered path-table shards (starting at [paths-01.json](paths-01.json)) and root shards covering all seven roots. The index declares disposition vocabulary, reusable policy records, reference count/fingerprint and shard paths. Row columns in every shard define file and unit records. Concatenate the path tables in their declared order; each table records its first global path ID. Large roots split their file rows across shards, with unit rows only in the first shard. Path and policy IDs index the shared tables; global unit IDs are unique across shards. Replacement paths are existing candidates, future destination strings are proposals, and `retirement ready` is false for every unit. Full reference records are rebuilt on demand to keep the stage diff reviewable. The snapshots are deterministic with respect to source bytes, tracked paths and source-line references.

This is a stage-specific migration gate, outside the permanent repository runner: later approved migrations must deliberately update its baseline and policies. `bash test/test.sh` remains the repository acceptance suite. No additional npm/Python package is required for the audit itself.

## Cache ideas extracted into draft

The [cache draft](../../draft/service/cache/README.md) is self-contained design input for the two future tasks. The [transfer receipt](transfers/cache.json) maps every reviewed source to concrete sections, with source hashes and commit provenance; no raw copy of the old architecture is retained as the result.

The scoped checker verifies extraction coverage, deletion of the standalone source and nine cache-only descriptions, dependency repairs, absence of the abandoned raw archive and unchanged current VP/runtime contracts. The remaining mixed descriptions are explicitly pending. This does not claim the old Go catalog is gone.

Snapshot numeric slots are anchored by the transfer receipt, not by archived instructions. Unused historical path entries and gaps in owner IDs are provenance rather than active source records. The round-trip test verifies actual assets and ownership independently. At WP closure preserve useful drafts/minimal provenance and remove execution-only records deliberately.
