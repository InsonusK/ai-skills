---
name: bounded-stage-prs
description: Preserve isolated stage acceptance when a large task needs several PRs.
problem: How should worktree delivery retain review boundaries across dependent stages and the final task PR?
decision: Use separate bounded stage branches into the task branch, start dependent stages after owner merges, and preserve reviewed revisions in the final assembly.
status: accepted
tags:
  - stack
  - concern/documentation
  - concern/documentation/adr
---

# Problem

Separate stage commits do not guarantee separately accepted changes. If an agent collapses planned stages to avoid merge waits, one oversized PR replaces the intended review boundaries. Starting the next stage with an unmerged predecessor repeats that predecessor's unaccepted diff. The bulk-authoring harness owns stage sizing; this decision owns its branch and acceptance flow.

# Selected variant

[[#Stage PRs into the task branch with owner merge checkpoints]]

# Searched variants

## Stage PRs into the task branch with owner merge checkpoints

**Selected.**

### Description

Create a worktree and branch per bounded stage from the task branch, target that task branch with its PR, and wait for owner merges before dependent stages. Track accepted stage PRs and revisions so the final task PR is an assembly review; isolate any new integration changes in another bounded stage.

### Benefits

- Each stage PR contains its own changes against accepted prerequisites.
- The owner retains merge control and can review the final assembly without repeating completed reviews.

### Costs

- Dependent work waits for owner merges; only independent work can proceed meanwhile.

## Collapse dependent stages into one PR

### Description

Use several commits in one stage branch so the agent can execute every wave without waiting.

### Benefits

- Continuous execution with fewer branch operations.

### Costs

- The combined diff can exceed the review budget and mixes acceptance boundaries.
- Commit separation alone does not provide separately accepted PRs.

## Copy unmerged predecessors into later stage branches

### Description

Branch from the task branch and carry earlier unmerged stage changes into each dependent branch.

### Benefits

- Dependent implementation can begin before owner review finishes.

### Costs

- Each PR includes earlier unreviewed changes and approval no longer identifies an isolated stage.
- Review corrections can require repeating or replacing copied work.
