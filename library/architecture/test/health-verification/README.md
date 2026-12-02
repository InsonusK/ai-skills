# Readiness verification evidence

The four deployment guides now reach the actual health listener privately: Kubernetes/Helm use a loopback Deployment port-forward; Compose/Swarm execute curl inside a running container. Helm probes use health.port rather than service.targetPort. Public API publications and liveness/readiness semantics are unchanged. The decision is recorded in the owning deployment skill's private-readiness-verification ADR.

## Checks — 2026-12-02

- `python3 library/architecture/test/health-verification/check.py`: all eight mode/port combinations pass (API 8080 with health 8081, and shared 8080). Rendered guide commands reach a real local HTTP fixture through a local forwarding fixture or checked Docker CLI fixtures. An invalid HTTP path fails curl. These fixtures verify command composition, not orchestration.
- Helm 3.16.4 `helm lint` and `helm template`: filled chart passes both health 8081 and 8080; rendered live/ready probes match the configured port.
- `bash test/test.sh`: passes, including backlog, template/conformance, diagrams, namespaces, design/placement, ADR checks and sync of 817 skills.
- `git diff --check`: passes. Independent fresh-eyes audit found no blocking command/exposure defect.

No real Kubernetes, Helm release, Docker Compose or Swarm deployment was exercised. The guides explicitly distinguish the chart Deployment name from the release name, the local forward from the remote health port, and the Swarm manager from the task node. Verification of one forwarded pod/task samples a replica; operators checking the entire rollout must inspect other replicas as stated in the guide.

## Scope and decisions

Modified artifacts: the owning deployment skill and its ADR registration; four guide templates; Helm values and Deployment probe template. New artifacts: the owning ADR, executable port-matrix check and this report. No new public health port or placeholder is introduced. The existing health-port placeholder also fills Helm health.port. This package remains independently reviewable against develop, within its 30-path budget.
