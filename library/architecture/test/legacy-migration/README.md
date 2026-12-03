# Legacy migration audit

The [review anchor](../../docs/legacy-architecture.md) owns the proposed execution invariants and decisions; [STATUS.md](STATUS.md) owns this stage's evidence and review manifest. The existing backlog cards own requirements and acceptance. No source relocation or removal is performed by these tools.

Run from the repository root:

```sh
python3 library/architecture/test/legacy-migration/audit.py
python3 library/architecture/test/legacy-migration/test_audit.py
python3 library/architecture/test/legacy-migration/audit.py --unit library/common-workflow/develop/api-develop-in-go.skill/api-develop-in-go.skill.md
python3 library/architecture/test/legacy-migration/audit.py --consumers library/common-workflow/architecture
```

`--write` refreshes the snapshots after a reviewed source/consumer change; inspect the resulting diff. `--export` writes the complete expanded ownership/disposition/reference model to stdout. Query modes rebuild and validate the model but do not claim snapshot freshness; the default command checks freshness. Only tracked files are inventoried; add new source files to the index before refreshing.

The [development map](development-map.json) is curated: it must cover exactly the seven old development skill entry points. Other dispositions are generated proposals from root/unit ownership rules in audit.py, not individually accepted migration decisions. Every source file belongs to one skill directory or support bundle. Archived/history assets can have a preservation disposition within an otherwise active owner. A `history-or-audit-tooling` reference role covers validation evidence and scripts; inspect a script before treating its reference as inactive.

The `legacy-audit-v3` snapshot consists of [inventory.json](inventory.json), ordered path-table shards (starting at [paths-01.json](paths-01.json)) and root shards covering all seven roots. The index declares disposition vocabulary, reusable policy records, reference count/fingerprint and shard paths. Row columns in every shard define file and unit records. Concatenate the path tables in their declared order; each table records its first global path ID. Large roots split their file rows across shards, with unit rows only in the first shard. Path addresses append without compaction; inactive policy slots are null and are not referenced by any current unit. Path and policy IDs index the shared tables; global unit IDs are unique across shards. Replacement paths are existing candidates, future destination strings are proposals, and `retirement ready` is false for every unit. Full reference records are rebuilt on demand to keep the stage diff reviewable. The snapshots are deterministic with respect to source bytes, tracked paths and source-line references.

This is a stage-specific migration gate, outside the permanent repository runner: later approved migrations must deliberately update its baseline and policies. `bash test/test.sh` remains the repository acceptance suite. The scanner also resolves JSON string paths relative to their containing files; source context still determines whether a hit is an active input or historical/illustrative data. No additional npm/Python package is required for the audit itself.

## Stage 2a — authoring decisions

The [authoring review](authoring/REVIEW.md) records exact proposed clause/asset dispositions and source-specific consumer treatment before stage 2b. Run `python3 library/architecture/test/legacy-migration/authoring/check.py` and its `test_check.py` for coverage, source/owner validity, fresh evidence and negative probes. Its ledgers are stage-specific review material, not permanent replacement contracts or deletion-slice manifests; backend retirement scope is already owner-authorized.

The owner discontinued old Go/.NET/Python implementations. Parent inventory class `implementation-to-retire` records this scope; only surviving current/supported dependencies require repair. Angular/Ansible are outside removal. No old test maintenance, equivalent replacement or backend compatibility profile is required.
