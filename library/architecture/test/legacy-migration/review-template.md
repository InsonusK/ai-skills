# Preparation review template

Use this format for one bounded architectural direction across Go, Python and .NET. State the source revision, reviewed scope and preparation status in a short introduction. Distinguish proposed actions from accepted decisions. Use the logging review as the worked example: [application logging](reviews/logging.md).

## 1. Old skills and action plan

List exact linked skill names and paths, not only responsibilities such as “Go logging.” Assign a local identifier to each entry for use in the comparison. Include shared dependencies when their semantics are being judged. State the reviewed portion explicitly when the whole skill is not in scope; record absence of a counterpart for a stack.

| Old ID / stack | Exact old skill — link to source | Reviewed scope | Proposed action and destination | Prerequisite / decision status |
|---|---|---|---|---|
| O-number / stack or shared | Actual skill name and path | Whole skill with owned assets, or named sections/templates only | Retain reference, merge useful content into a named owner, rewrite, or retire; say where useful requirements/provenance survive | Concrete consumer/history repair or unresolved decision; proposed/accepted/deferred |

A plan names the affected source, resulting action and receiving owner or retained evidence. “Investigate,” “superseded,” or “remove later” alone is not an action plan. Explain mixed outcomes within a skill; review of a logging section cannot retire the whole CLI skill.

## 2. Current skills with overlapping responsibilities

List exact linked current skill names and paths, including shared specifications and their applicable stack extensions. These are existing comparison owners, not necessarily skills created or edited by this PR. Give each a local identifier and identify supporting constraints separately from implementations.

| Current ID / stack | Exact current skill — link to source | Existing overlapping responsibility | Related old IDs / role |
|---|---|---|---|
| N-number / stack or shared | Actual skill name and path | What is already delivered or specified here | Old IDs; realization, shared contract or supporting constraint |

A planned VP is labeled planned, not a delivered replacement. If no current owner exists, say so and identify the future task or proposed owner; do not manufacture a skill path. A similar name is not evidence of equivalent behavior.

## 3. Old decisions, current decisions and conclusions from the delta

Compare one behavior, requirement or architectural decision per row. Name the old and current IDs from the two inventories so every conclusion is traceable. Every old entry and every current entry must participate in the comparison or have an explicit scoped-out explanation.

| Old decision — topic, source ID(s) and example | Current decision — owner ID(s) and example | Delta → conclusion and next action |
|---|---|---|
| One concrete responsibility: actual contract/behavior and a short call, setting or output example | Actual contract/behavior and a comparable example; state absence when applicable | Classify the difference, explain its value, recommend a concrete action and name its target |

Prefer paired examples where the interfaces or behavior differ. Mark illustrative snippets as illustrations of real APIs, and distinguish implemented behavior from prose requirements, planned work and untested claims. For a setting, show old/new settings and their effect; for a logging contract, show a call/output distinction rather than only package names. Keep detailed source/test evidence below the three tables.

Classify each delta as covered unchanged, reworked/improved, missing in the current delivery, not delivered in the old source, or obsolete/conflicting. If useful behavior is missing, recommend extending a named existing skill, introducing a justified separately composable VP, preserving it for a named future task, or declining it with a reason. Do not equate missing configuration with a missing underlying library mechanism. Compare managed contracts (named declarations, ownership, uniqueness and stability) separately from serialization primitives: writing an ID value does not deliver its registry.

## Decisions and evidence after the comparison

Summarize what the owner is asked to accept: per-source outcomes, useful requirements to preserve, and follow-up choices. Record a named owner/task and decision status; a proposed extension is not a delivered capability or an automatically approved implementation stage. Include required consumers, owned support/ADR treatment and cutover prerequisites before any deletion.

Then provide source/template/ADR links, runtime/test evidence and its limits, mechanical checks, reviewed revision and the stage/PR record. Evidence must support the table rather than substitute for naming the old/current skills. A preparation PR states whether it changes only review documents or also implements an accepted action. Completion of a comparison does not imply completion of migration, removal or the WP.
