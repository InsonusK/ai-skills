---
name: bulk-authoring-harness
description: How to run a large authoring or migration task that produces many interdependent artifacts, so the user reviews an anchor document and objective checks instead of every file
whenToUse: when one task will create or migrate more artifacts than the user can realistically review file-by-file — a catalog of skills or solution skills, a plateau/solution tree, a large documentation set, or a code migration spanning many files — especially when the artifacts cross-reference each other
updated: 20261201
adr:
  - adr/reviewable-stage-budgets.md
tags:
  - skill/core
  - stack
  - concern/architecture
  - concern/documentation
---

# Goal
- **Review the shape, not the volume** - The user's review load shifted from "read every produced file" to "review one short anchor document, then trust mechanical checks and a fresh-eyes audit".
- Architectural drift, broken cross-references, and format violations caught by a failing check rather than reaching the user.
- The user kept in the loop only for genuine architectural forks, not for volume.

# Core Principle
- **The anchor document is the contract** - Before authoring the bulk, write one short document stating every invariant the produced artifacts must satisfy — structure, naming, link conventions, the domain rules they encode, what a copied artifact must change. The user reviews this once; every later artifact is checked against it, not read on its own.
- **Objective checks over human reading** - A cross-reference either resolves or it does not; a format rule is either followed or not; a build either passes or not. Prefer a check that answers yes/no over asking the user to notice a problem.
- **Fresh eyes per batch, not per file** - A reviewer (subagent or separate pass) that did not author the batch catches drift the author is blind to. Run it once per batch against the anchor document and the relevant design skills — not once per file.
- **Block only on real forks** - Most work is execution against the anchor document. Record every choice in a decisions log; interrupt the user only for entries that are genuine architectural forks with real trade-offs, marked distinctly.
- **Harness is additive to the design skills** - This skill governs how the work is organised and verified; it does not replace the design skills that govern each artifact's content (e.g. [[library/design/skill-design.skill/skill-design.skill.md|skill-design]], [[library/common-workflow/architecture/design/solution-create.skill/solution-create.skill.md|solution-create]]).

# Workflow
1. **Scope and plan.** List every artifact to produce, classify each (copy-as-is / copy-and-modify / new), and group them into separately reviewed stages under [[#Bound each stage review]] and [[#Separate kinds of change]]. Write the plan to a status document in the target tree.
2. **Write the anchor document** (`INVARIANTS.md` or similar) in the target tree: the baseline every artifact assumes, the fixed vocabulary, the link/naming conventions, the per-classification change checklist, and the mapping from units-of-work (features, requirements, VPs) to artifacts. Get the user's review before authoring the bulk.
3. **Write the check script** (`check.sh` or similar) in the target tree: every wiki/relative link resolves; every declared dependency/reference resolves; no forbidden format construct is present; every unit-of-work maps to at least one artifact and vice versa. It exits non-zero on any failure and is re-runnable.
4. **Start the decisions log** (`DECISIONS.md`): one line per choice made during execution, with genuine architectural forks marked distinctly (e.g. a leading `⚠️`).
5. **Per wave:** author the wave's artifacts against the anchor document; run the check script and fix every failure; run a fresh-eyes audit of the wave against the anchor document plus the relevant design skills and fix confirmed defects; update the status document; commit the wave as one commit with a skimmable summary, then deliver its separate stage PR under [[#Publish each stage separately]].
6. **Ground truth.** Where the artifacts have an objective test — code that builds, tests that run, diagrams that render, an example application — run it and require it to pass before the task is done.
7. **Hand-off.** Point the user at the anchor document, the check script's clean output, the per-wave commits, the decisions log (⚠️ entries especially), the stage-review manifest, and the ground-truth result.

# Rule

## MUST

### Anchor document before bulk
Write the anchor document and have the user review it before authoring more than the first sample artifact.
- Risk: without an agreed contract, every artifact encodes the author's in-the-moment assumptions, they drift apart across the batch, and the only way to find the drift later is the file-by-file review this skill exists to avoid.
- Fix: write the invariants down first; treat the user's review of that one document as the review of the whole batch's shape.

### Bound each stage review
Split any planned wave exceeding 300 changed paths or a lower hosting review limit into smaller stages before authoring the bulk.
- Violation: Treating a 1,000-file mechanical migration as one reviewable stage, or relying on a check script to compensate for a truncated diff.
- Risk: The review interface hides changes and the owner cannot establish what was accepted.
- Fix: Budget all additions, deletions, edits and required consumer repairs, counting a move as a deletion plus an addition; partition large homogeneous changes by independent subtree, stack or capability, keep every intermediate stage valid and checked, and redesign the boundary if its smallest valid slice exceeds the budget. The review-budget decision is recorded in [[./adr/reviewable-stage-budgets.md|reviewable-stage-budgets]].

### Separate kinds of change
Give mechanical relocation, behavioral or contract changes, and documentation or test reorganization their own stages when they can be validated independently.
- Violation: Combining future-work planning, thousands of implementation moves and verification-tool relocation in one stage PR because they share a final task.
- Risk: Repeated mechanical changes obscure substantive edits and make failures difficult to attribute.
- Fix: Keep each stage to one review question, including only the consumer repairs needed for that stage, and split an oversized single-kind stage further under [[#Bound each stage review]].

### Publish each stage separately
Deliver every planned stage as its own PR into the final task branch before presenting the aggregate result for acceptance.
- Violation: Renaming several planned stages as waves or commits inside one oversized PR to avoid intermediate review or merge waits.
- Risk: Separate commits do not provide separately accepted PR boundaries, and later stages can silently incorporate unreviewed changes.
- Fix: Follow the repository's stage-worktree workflow, wait for the owner to merge prerequisites before starting dependent stages, and record each stage PR, merged revision, checked scope and result in a review manifest; the aggregate PR may exceed the stage budget only as an assembly of reviewed stages, with any new integration edits reviewed in a separate bounded stage.

### Verify the actual review surface
Check the complete local diff against the intended PR target and its display limits before requesting review.
- Violation: Trusting an incomplete hosting file list or assuming rename detection makes every moved path visible.
- Risk: An estimated small stage becomes an oversized PR, or generated and duplicate files hide unexpected deletions.
- Fix: Count changed paths with `git diff --no-renames --name-only {target}...HEAD`, inspect the full local name/status diff and published comparison for truncation, and split the stage before review if it exceeds [[#Bound each stage review]]; automated evidence supplements a visible stage diff.

### Every batch passes the check script
Run the check script after each wave and fix every failure before committing that wave.
- Risk: a broken cross-reference or missing dependency committed in wave 2 is discovered in wave 6, after five more waves built on top of it.
- Fix: make the check script a gate on each commit, not a final step.

### Fresh-eyes audit per batch
Have a reviewer that did not author the batch audit it against the anchor document and the governing design skills, and fix every confirmed defect before moving on.
- Risk: the author cannot see their own consistent-but-wrong assumption; it propagates through every remaining wave unchallenged.
- Fix: a subagent or a deliberately separate pass, once per wave, checking conformance not style.

### Commit each wave separately
Make one commit per wave, with a message summarising what it produced and changed.
- Risk: a single giant commit at the end cannot be reviewed by diffstat, cannot be bisected, and cannot be partially reverted.
- Fix: commit per wave; the user reviews the message and diffstat and dives into the diff only when something looks off.

### Log decisions, gate on forks
Record every non-mechanical choice in the decisions log, mark genuine architectural forks distinctly, and stop for the user only on those.
- Risk: either the user is interrupted for trivial choices until they stop paying attention, or a real fork is decided silently and discovered much later.
- Fix: log everything, escalate only the marked forks, keep the rest moving.

### Run the ground-truth test where one exists
When the artifacts can be objectively exercised — a build, a test suite, a render, a runnable example — do it and require it to pass.
- Risk: a catalog of documents that all pass link and format checks can still describe a system that does not work; nothing but execution catches that.
- Fix: build the example, run the tests, render the diagrams — make the objective check part of "done".

### Do not lower the per-artifact standard
Apply the normal design skills to every artifact; the harness reduces review effort, not authoring rigor.
- Risk: "there is a safety net" becomes an excuse for shallow artifacts, and the net was only ever designed to catch drift and broken links, not sloppy content.
- Fix: each artifact still meets its own design skill's checklist; the harness is additive.

## SHOULD

### Keep the anchor document short
Keep the anchor document short enough to review in one sitting — it is a contract, not a manual.

### Make the check script cheap to run
Make the check script cheap to run so it is run often, not saved for the end.

### Seed the audit for conformance
Seed the fresh-eyes audit with the specific design skills and the anchor document, so it checks conformance rather than re-deriving opinions.

### Keep the status document current
Keep the status document current so an interrupted task can resume without re-deriving where it stopped.

## MAY

### Skeleton for consumer-less artifacts
Reduce depth on artifacts that have no consumer yet (aspirational or placeholder units): a complete skeleton plus an explicit "draft contract" marker, with full authoring deferred until a real consumer exists.

### Combine tracking files for a small task
Combine the status document, the anchor document, and the decisions log into one file for a smaller task.

# Check list
- [ ] Every artifact to produce is listed, classified, and grouped into review-sized waves in a status document.
- [ ] Every stage satisfies [[#Bound each stage review]] and [[#Separate kinds of change]], including its consumer repairs.
- [ ] The actual target diff satisfies [[#Verify the actual review surface]].
- [ ] An anchor document states every invariant the artifacts must satisfy, and the user has reviewed it.
- [ ] A re-runnable check script verifies link resolution, dependency resolution, format compliance, and unit-of-work coverage, and exits non-zero on failure.
- [ ] A decisions log exists; architectural forks are marked distinctly and were the only things escalated to the user.
- [ ] Each wave was checked, audited by fresh eyes, and committed as its own commit.
- [ ] Stage PRs and aggregate acceptance satisfy [[#Publish each stage separately]]; the review manifest identifies all accepted stages and remaining integration edits.
- [ ] The ground-truth test (build / tests / render / runnable example) was run and passed, where one exists.
- [ ] Each artifact still satisfies its own governing design skill's checklist.
