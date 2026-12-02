---
name: service-reference-with-cli
description: Generalize the service feature reference with a CLI input interface
problem: A web-only scope excludes CLI even though input, storage, work execution and outbound capabilities are orthogonal in the existing feature model.
decision: Preserve the Service feature hierarchy and dependencies, add CliApi under InboundSync, and distinguish interface selection from process lifecycle.
status: accepted
tags:
  - stack
  - concern/architecture
  - concern/documentation
  - concern/documentation/adr
---

# Problem
The existing reference expresses service capabilities and storage/work guarantees.
Deriving a replacement feature map from current VP names hides missing features,
while treating CLI as a separate product family duplicates the same capabilities.

# Selected variant
[[#One Service and Application reference with CLI input]]

The owner approved generalizing the existing reference by adding CLI.

# Searched variants

## One Service and Application reference with CLI input

**Selected.**

### Description
Keep Common/TestConformance, Storage, Inbound/Outbound, TaskBox, task criticality
and every existing dependency. Add CliApi next to HttpApi and GrpcApi under
InboundSync, naming that group interface. Inbound stays optional. Catalogs record
one-shot versus long-running execution separately; a CLI can enqueue tasks for
a separate worker. Feature classification and implementation coverage remain
different artifacts. Keep the old reference path stable for existing links.

### Benefits
- Preserves existing capability questions, dependency groups and guarantees.
- Expresses CLI, network-entry and worker compositions without duplicating models.
- Missing current implementations remain visible instead of removing capabilities.

### Costs
- Realizations must state process lifetime and worker hosting constraints explicitly.
- The historical web-service path is broader in meaning than its filename.

## Separate web and CLI feature references

### Description
Retain the web model and create a second model for command-line applications.

### Benefits
- Each model can emphasize its common runtime lifecycle.

### Costs
- Storage, outbound calls, task guarantees and testing capabilities are duplicated.
- Combined or worker-only applications cross an artificial model boundary.

## Derive the feature map from current VP implementations

### Description
Use current VP names and the minimal runnable example as the feature taxonomy.

### Benefits
- Implementation status is easy to display.

### Costs
- Missing test/cache capabilities and task-criticality relationships disappear.
- Product capabilities become coupled to current packaging and implementation gaps.
