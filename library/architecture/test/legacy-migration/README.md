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

## Executed cache-source retirement

The [permanent cache reference](../../docs/service/reference/cache/README.md) preserves the eight retired Go source files and eight example extracts with original bytes and SHA-256 provenance. Its manifest records the 52 pre-cutover consumer files; it is not a new skill or runtime. The scoped checker above verifies the cutover, while the main inventory describes remaining legacy assets. Reference snapshots, including their old ADR, are classified as history rather than current decisions.

After this execution the inventory has 3251 remaining assets and 679 skill entry points; the retired source is covered separately by its manifest. `retirement_ready: false` applies to the remaining proposed units, not to an executed, separately accepted removal. At WP closure preserve the useful reference/provenance and rehome any permanent checks; execution-only logs and obsolete stage checks may be removed deliberately.

Snapshot IDs retain their original ordering across this retirement: retired path/owner slots are anchored by the permanent reference manifest, while new reference consumers append to the path tables. Unused historical path entries and gaps in owner IDs are provenance, not active source records. The scoped checker compares all 3432 original path IDs and 719 surviving owner IDs with the accepted baseline; the round-trip regression verifies actual asset/ownership coverage separately. This avoids renumbering unrelated stack shards and keeps the published diff reviewable.
