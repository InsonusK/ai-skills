# Permanent Mermaid check

Install Node >=24 and set up locked dependencies outside the published skill tree:

```sh
bash test/mermaid/setup.sh
python3 test/mermaid/test_validator.py
bash test/mermaid/check.sh
bash test/test.sh
```

The adapter copies the skill-owned validator verbatim beside dependencies in ignored test/tmp/mermaid, verifies that its lock matches the shipped lock, and invokes it on explicit active source roots. Missing/stale dependencies fail with the setup command. The implementation and dependencies ship under library/design/mermaid-diagram.skill/scripts; the skill does not reference this adapter. Consumers can copy that scripts directory to their own tooling/cache directory and run npm ci there, then invoke validate.mjs with their root/targets.

Scope: library/architecture, library/develop, library/devops, library/common-workflow, library/ansible, library/design and skills. Both standalone .mmd and inline Mermaid in .md are selected recursively. Frozen library/{angular,dotnet,go,python}/architecture catalogs, generated skills and installed dependencies are not selected. No git command, origin/develop ref or migration diff is used. test/treeview-migration/STATUS.md is unchanged historical evidence; its old commands describe that completed migration.

The architecture conformance adapter keeps architecture-specific rule reconciliation and plain-text layout checks; shared syntax/config/import rules live solely in the portable validator. Architecture participant-file and aggregate placement checks stay with their existing owners.

## Evidence — 2026-12-02

- Locked npm ci setup passes. The previously failing treeView file-layout diagrams parse with Option provided before Mermaid import; all 157 diagrams pass across the active scope.
- Independent consumer fixtures outside this repository cover valid flow/tree/sequence, real imports, illustrative fenced imports, malformed syntax/fences, absent/wrong tree config, inline flow/sequence size, standalone placement, sequence numbering/activation, explicit numbering with notes, comments masquerading as activation and Mermaid fence attributes. Unsupported explicit files and empty invocations fail.
- Independent fresh-eyes audit identified config/runtime/AST/fence/placement/link issues; fixes have regression coverage. Minimal active consumer repairs resolve parser errors, add sequence conventions and extract diagrams past the existing thresholds. Frozen catalogs are untouched.
- Graphical MPE preview, architecture correctness, real project correspondence, activation coverage per branch and uncommon standalone diagram size semantics remain manual. Parser success is not a visual review.

The Ubuntu and Windows sync workflows install Node 24 and run the locked setup before their normal runners; the PowerShell runner invokes the same adapter via Git Bash. Windows execution was not available locally.

- Common-runner mutation proof: a temporary malformed diagram under library/design causes test/test.sh to exit nonzero before later gates; restoring it passes. A git shim that always exits 99 does not affect the adapter; missing dependency cache causes an explicit setup error.
- Final test/test.sh passes, including the permanent adapter, portable regression fixtures, architecture gates, ADRs and sync of 817 skills. The setup was executed from the lock; no installed npm dependency is shipped inside a skill directory.
- Owner approved the execution anchor by merging PR #348. This independent package targets develop and remains within the 150-path review budget, counting moves as deletion plus addition.

## Windows checkout correction

PR #351's Windows job reached the validator and reproduced a Mermaid frontmatter parse failure on CRLF standalone diagrams. Normalize diagram input to LF before parsing/config inspection; the new binary-written CRLF treeView fixture fails before the correction and passes afterward. This is a separate review correction into the package branch. Linux full-runner verification and CRLF reproduction are local; corrected native Windows CI runs after the owner merges this correction into the package branch.

Correction verification: the full common runner passes and an independent active-source mirror with every Markdown/Mermaid file written as CRLF passes all 157 diagrams. Fresh-eyes audit found no remaining blocker in the three-file correction.
