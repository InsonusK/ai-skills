---
name: reviewable-stage-budgets
description: Bound bulk-work reviews by visible diff size and one kind of change.
problem: How can large migrations remain reviewable when hosting interfaces truncate their diffs?
decision: Budget stages conservatively before bulk work, separate kinds of change, and accept each stage through its own PR before aggregate review.
status: accepted
tags:
  - stack
  - concern/architecture
  - concern/documentation
  - concern/documentation/adr
---

# Problem

A mechanical migration can be low complexity yet exceed the owner's review surface. Shared copies also make rename detection ambiguous. Combining planning, thousands of file moves and test reorganization leaves important changes hidden in the aggregate diff even when checks pass. The [GitHub diff limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits#diff-limits) explain why a successful file-list query or a set of commits is insufficient evidence that the whole comparison is visible.

# Selected variant

[[#Budget stages and separate review questions]]

# Searched variants

## Budget stages and separate review questions

**Selected.**

### Description

Use the owning skill's conservative path budget, separate independently verifiable kinds of change and partition oversized homogeneous migrations further. Verify actual size before review, publish each stage separately and retain its acceptance in a manifest. A final aggregate PR may assemble already reviewed stages; fresh integration edits require their own bounded review.

### Benefits

- The owner can inspect complete stage diffs and identify which behavior or organization change was accepted.
- A limit independent of rename detection catches duplicate scenarios and move-as-delete/add presentations.
- The final review checks assembly and outstanding obligations without rereading every approved stage.

### Costs

- More stage PRs and owner merge checkpoints are required.
- Partitioning must preserve valid intermediate references and include each slice's consumer repairs.

## Keep one PR with separate commits and objective checks

### Description

Keep the entire migration in one PR, with per-wave commits, an inventory and passing checks.

### Benefits

- Fewer owner merge checkpoints and no wait between dependent waves.

### Costs

- The PR comparison can hide files, while duplicate content can produce misleading rename pairings.
- The owner must reconstruct acceptance from commits and cannot isolate review approval by PR.

## Split only by kind of change with a generous file allowance

### Description

Separate planning, mechanical and behavioral work but allow a homogeneous migration to contain thousands of files.

### Benefits

- Substantive changes are easier to distinguish and homogeneous execution remains simple.

### Costs

- A single mechanical stage can still exceed hosting limits and hide consumer repairs or deletions.
- Raising the budget does not restore the missing review surface.
