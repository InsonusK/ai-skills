---
name: rejected-loaded-data-is-service-failure
description: Stop caller validation kinds at stored entity reconstruction
problem: Constructors can classify corrupt stored data as invalid caller input
decision: Preserve diagnostic text but remove kind-bearing causes at reconstruction boundaries
status: accepted
tags:
  - stack
  - concern/documentation/adr
---

# Problem
A constructor rejects an empty or overlong stored title using the same invalid kind as direct caller input. Recursive error inspection then blames a caller reading the stored value. The distinction belongs at reconstruction, not in the domain constructor or public transport table.

# Selected variant
[[#Remove classification at reconstruction]]

# Searched variants

## Remove classification at reconstruction
**Selected.**

### Description
Go and Python services that turn rows into entities replace constructor rejection with an unkinded service failure, keeping diagnostic text but no kind-bearing cause. EF repositories intercept materializing read outcomes, including projected and asynchronous reads, clear partial tracking and retain exception text without InnerException. HTTP/gRPC clients already use this arrangement for rejected upstream entities. Existing HTTP/gRPC tables sanitize unkinded failures; the CLI retains its existing diagnostic text and service-failure exit code 1. Command logging retains diagnostics.

### Benefits
- Caller constructors and invalid-input semantics remain unchanged.
- Existing internal failure behavior applies without a new public kind.
- Driver unavailable, conflict and other established outcomes are not caught by the reconstruction repair.

### Costs
- The original typed constructor cause is deliberately unavailable for classification.
- Diagnostic text must retain the rejected entity/source context for logs.

## Preserve a constructor cause

### Description
Wrap the constructor exception normally and rely on outer transport sanitization.

### Benefits
- Original typed cause remains inspectable.

### Costs
- Current recursive kind inspection recovers caller-invalid and returns the wrong public outcome.

## Add a public corruption kind

### Description
Introduce another error kind and transport table row.

### Benefits
- A distinct public classification.

### Costs
- Expands the public contract unnecessarily; the existing internal service-failure outcome already expresses the required behavior.
