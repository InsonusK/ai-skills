---
name: private-readiness-verification
description: Reach the configured health listener without public management publication
problem: Published API ports do not reach a separate health listener
decision: Use local Deployment forwarding or in-container curl and a dedicated Helm health port
status: accepted
tags:
  - stack
  - concern/documentation/adr
---

# Problem
The guides probe the published API port even when health runs on a management port. Helm also sends its probes to the API port.

# Selected variant
[[#Private readiness verification]]

# Searched variants

## Private readiness verification
**Selected.**

### Description
Forward loopback port 18081 directly to a Deployment's health port for Kubernetes/Helm. Run curl inside a running Compose/Swarm container. Helm probes use health.port independently of service.targetPort. Fill both health-port and health.port from the actual process listener.

### Benefits
- Works for separate and shared health listeners without opening public management ports.
- Keeps readiness and liveness meanings unchanged.

### Costs
- Requires cluster port-forward permission or access to the node hosting a Swarm task.
- A forward/task check samples a replica; rollout verification may require checking additional replicas.

## Publish management ports

### Description
Add public management publications and curl them from the host.

### Benefits
- Simple host curl.

### Costs
- Changes exposure policy solely for verification.
- Kubernetes Service and Docker routing configuration acquire unnecessary public endpoints.
