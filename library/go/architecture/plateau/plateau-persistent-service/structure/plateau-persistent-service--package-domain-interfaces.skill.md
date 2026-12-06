---
name: plateau-persistent-service--package-domain-interfaces
description: internal/domain/interfaces package of the plateau-persistent-service plateau
whenToUse: when adding a new outbound port, or creating or editing a file in internal/domain/interfaces
domain: skill
type: template
plateau: plateau-persistent-service
version: 20260917040000
tags:
  - skill/template/package
  - plateau/plateau-persistent-service
created_by:
  - "[[library/go/architecture/solutions/solution-go-domain-ports.skill/solution-go-domain-ports.skill.md|solution-go-domain-ports]]"
  - "[[library/go/architecture/solutions/solution-external-integration.skill/solution-external-integration.skill.md|solution-external-integration]]"
  - "[[library/go/architecture/solutions/solution-persistent-db.skill/solution-persistent-db.skill.md|solution-persistent-db]]"
updated: 20261206
---

**Retired cache contribution.** The `solution-cached-db` instructions and their copies below are historical reference, not an available solution for new composition. Use the current Service catalog for new work; cache VP delivery remains planned. Other contributions in this legacy material await their own review.

# Goal
Give the domain a package to declare what it needs from the outside world, without knowing which infrastructure provides it. Created empty by `solution-go-domain-ports`; `solution-external-integration` was the first solution to add a port to it, `solution-cached-db` the second, `solution-persistent-db` the third.

__Applied solutions:__
- [[library/go/architecture/solutions/solution-go-domain-ports.skill/solution-go-domain-ports.skill.md|solution-go-domain-ports]] - [[library/go/architecture/solutions/solution-go-domain-ports.skill/Implementation/internal/domain/interfaces/Package.create.md|internal/domain/interfaces]]
- [[library/go/architecture/solutions/solution-external-integration.skill/solution-external-integration.skill.md|solution-external-integration]] - [[library/go/architecture/solutions/solution-external-integration.skill/Implementation/internal/domain/interfaces/{port}.go.create.md|reputation.go]]
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/domain/interfaces/{cache-port}.go.create.md.txt|reputation_cache.go (archived source)]]
- [[library/go/architecture/solutions/solution-persistent-db.skill/solution-persistent-db.skill.md|solution-persistent-db]] - [[library/go/architecture/solutions/solution-persistent-db.skill/Implementation/internal/domain/interfaces/{store-port}.go.create.md|link_history.go]]

# Core Principles
Declares interfaces (and the value types/sentinel errors they use) only — never an implementation.

# Structure
## Repository place
```
internal/
  domain/
    interfaces/
```
## Package Structure
```
internal/domain/interfaces/
  reputation.go        ← ReputationChecker port, see plateau-persistent-service--file-domain-interfaces-reputation.skill.md
  reputation_cache.go  ← ReputationCache port, see plateau-persistent-service--file-domain-interfaces-reputation-cache.skill.md
  link_history.go       ← LinkHistory port, see plateau-persistent-service--file-domain-interfaces-link-history.skill.md
```

## Directory and file skills
| Directory\|file | Description | Pattern skill |
| --------------- | ----------- | -------------- |
| reputation.go | `ReputationChecker` port + `Reputation` value type + `ErrUnavailable` | [[library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-domain-interfaces-reputation.skill.md]] |
| reputation_cache.go | `ReputationCache` port | [[library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-domain-interfaces-reputation-cache.skill.md]] |
| link_history.go | `LinkHistory` port + `LinkHistoryEntry` value type | [[library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-domain-interfaces-link-history.skill.md]] |

# What Does NOT Belong Here
- Any concrete type from an infrastructure library — belongs to the adapter package that implements the port.
- Business logic — belongs to `internal/domain/services`.

# Allowed Dependencies
- Standard library only (`context`, `errors`, `time`).

# Rules
MUST:
- Every interface added to this package must be named for the domain's need, never for the technology that will implement it.
- Never let this package import anything under `internal/infrastructure` or `internal/api`.

__Applied solutions:__
- [[library/go/architecture/solutions/solution-go-domain-ports.skill/solution-go-domain-ports.skill.md|solution-go-domain-ports]] - [[library/go/architecture/solutions/solution-go-domain-ports.skill/Implementation/internal/domain/interfaces/Package.create.md#MUST|internal/domain/interfaces]]

# Check list
- [ ] No import outside the standard library.

__Applied solutions:__
- [[library/go/architecture/solutions/solution-go-domain-ports.skill/solution-go-domain-ports.skill.md|solution-go-domain-ports]] - [[library/go/architecture/solutions/solution-go-domain-ports.skill/Implementation/internal/domain/interfaces/Package.create.md|internal/domain/interfaces]]
