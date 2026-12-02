# Make Mermaid skill validation reusable and permanent

Status: Completed

Workpackage: [wp-mermaid-validation](README.md#wp-mermaid-validation)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: during PR #339 review the owner asked whether test/treeview-migration is obsolete migration scaffolding or a useful permanent check. The agreed direction keeps reusable diagram validation, removes migration-specific execution assumptions and connects the repository check to its normal runner. The owner explicitly chose to merge the current refactoring as it stands and schedule this follow-up separately.

The existing migration harness is not called by test/test.sh. Its selection depends on diff against origin/develop, it partly duplicates architecture diagram conformance and its headless Mermaid environment lacks the browser Option constructor. A diagnostic run with that constructor supplied parsed 58 selected diagrams successfully; the temporary workaround was not committed and is not a permanent fix.

## Sources and scope

- [Mermaid skill and current rules](../../../../design/mermaid-diagram.skill/mermaid-diagram.skill.md)
- [Permanent repository adapter](../../../../../test/mermaid/check.sh)
- [Portable validator regression checks](../../../../../test/mermaid/test_validator.py)
- [Portable parser and locked dependencies](../../../../design/mermaid-diagram.skill/scripts)
- [Repository test runner](../../../../../test/test.sh)
- [Architecture diagram checks](../../../test/diagram-conformance/check.py)
- [Architecture participant-file checks](../../../test/check-vp-diagrams.sh)
- [Architecture placement checks](../../../test/layout-placement/check.py)

This card owns three requested results: a script shipped with mermaid-diagram, a generalized adapter based on test/treeview-migration, and invocation from test/test.sh. It is repository-wide validation follow-up, tracked here because it originated in the architecture integration review; it does not add a Service VP or change feature/readiness records.

## Dependencies and start condition

Start in its own workpackage after wp-refactoring merges into develop. Do not add these implementation changes to PR #339 or make this task a new blocker for #310. Effort is low under the agreed rubric: the rules and ownership are settled, and the remaining work is bounded scripting, migration and regression checks.

## Expected result

1. Add a reusable validation script to the maintained mermaid-diagram skill and document how consumers invoke it, supply their target files/root and install its dependencies. Check machine-verifiable application of the skill, including syntax, real imports, required treeView configuration, diagram-size placement and sequence conventions where mechanically checkable. Keep the script portable: no dependency on this repository's paths, test directory, branch names or migration history. If supporting assets require converting the flat skill to Human Dir, follow skill-design/library-layout conventions and repair all consumers in the same bounded stage.
2. Adapt the existing test/treeview-migration logic into a general repository test that calls the skill-owned script instead of duplicating its rules. Remove dependence on origin/develop and a completed migration; use an explicit stable scope of active source files, including standalone .mmd and inline Mermaid, and distinguish real embeds from illustrative import examples. Use a permanent test name/home such as test/mermaid and repair entry points. Preserve the old migration status as historical evidence. Fix the headless DOM environment, including Option, and define reproducible dependency setup. Deduplicate shared syntax/config/import checks with architecture conformance while keeping architecture-specific participant/path/ownership checks with their owners.
3. Add the generalized repository test to test/test.sh. The normal invocation must execute it and propagate nonzero results; missing dependencies or unsupported input must not silently become success. Retain the current policy of excluding frozen legacy catalogs rather than expanding into legacy cleanup.

Parser/style success proves machine-checkable diagram conventions, not correctness of a depicted architecture, correspondence to every real project file, or visual readability. Preserve those distinctions in the script instructions and reports. Graphical Markdown Preview Enhanced inspection remains a separate requirement; this task must not silently relabel parsing as visual review.

## Validation

Run the reusable validator against a small independent consumer fixture outside this catalog and verify it needs no repository-private files. Include positive and negative cases for malformed Mermaid, missing imports, bad/missing treeView configuration and supported size/sequence rules; illustrative import placeholders must not fail as real file references. Verify the previously failing diagram parses with the permanent headless setup.

Run the repository adapter without origin/develop, then the full test/test.sh. Demonstrate that an intentionally broken in-scope diagram causes the common runner to fail and valid inputs pass. State unsupported/manual checks explicitly. Run affected link/sync checks after any skill relocation and ensure the portable skill never references its repository adapter. Record results under the owning test area, not as explanatory architecture documentation.

## Open decisions

The owner approved all three deliverables and their separation from the current merge. Exact script/runtime details are routine implementation choices under the existing Mermaid and skill-delivery standards. If a rule cannot be checked reliably, report the limitation or missing definition rather than silently weakening the skill or inventing a new architecture requirement.

## Delivery evidence

The [permanent check report](../../../../../test/mermaid/README.md) records the portable skill-owned validator, stable repository adapter, locked setup, independent positive/negative fixtures, common-runner failure propagation and fresh-eyes audit. The active scope passes 157 diagrams. The migration status is preserved as historical evidence. Graphical MPE review and architecture correctness remain separate manual checks; local Windows execution is not claimed. Owner accepted the result and merged it into develop.

## Owner acceptance

Completed on 2026-12-02: the owner accepted the result and merged [PR #351](https://github.com/InsonusK/ai-skills/pull/351) into develop. The accepted package includes [review PR #353](https://github.com/InsonusK/ai-skills/pull/353), covering Windows CRLF input and confirmation before adding validation to existing CI/CD or test commands.
