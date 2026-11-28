---
name: scoped-verifiable-delivery
description: How should a VP be delivered when only its spec or some applicable stacks are requested?
problem: How should a VP be delivered when only its spec or some applicable stacks are requested?
decision: Keep shared guarantees in the normative spec, implement only the requested realizations, and publish readiness independently from observed verification evidence.
status: accepted
tags:
  - stack
  - concern/architecture
  - concern/documentation
  - concern/documentation/adr
---

# Problem
How should a VP be delivered when only its spec or some applicable stacks are requested?

# Selected variant
[[#Deliver the agreed scope and prove its guarantees]]

# Searched variants

## Deliver the agreed scope and prove its guarantees

**Selected.**

### Description
Keep shared guarantees in the normative spec, implement only the requested realizations, and publish readiness independently from observed verification evidence.

### Benefits
- Spec-only work can be useful without fictitious implementation claims.
- Delivered languages share conformance behavior while retaining their own integration mechanics.

### Costs
- Undelivered stack work and unresolved constraints must remain explicit in maps and tasks; changes to shared guarantees require impact assessment of existing realizations even outside the requested implementation scope.

## Require all supported stacks together

### Description
Create every language realization whenever a spec changes.

### Benefits
- Nominally uniform catalog coverage.

### Costs
- Unrequested work expands scope and encourages placeholders or weakened checks.

## Write a separate contract in every stack

### Description
Let each stack define the same named VP independently.

### Benefits
- Each implementation can progress without shared authoring.

### Costs
- One name promises incompatible behavior across languages.
