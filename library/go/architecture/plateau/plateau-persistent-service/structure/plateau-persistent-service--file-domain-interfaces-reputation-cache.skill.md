---
name: plateau-persistent-service--file-domain-interfaces-reputation-cache
description: internal/domain/interfaces/reputation_cache.go of the plateau-persistent-service plateau
whenToUse: when creating or editing internal/domain/interfaces/reputation_cache.go, or reviewing the ReputationCache port's shape
domain: skill
type: template
plateau: plateau-persistent-service
version: 20260917040000
tags:
  - skill/template/file
  - plateau/plateau-persistent-service
created_by: []
updated: 20261206
---

**Retired cache contribution.** The `solution-cached-db` instructions and their copies below are historical reference, not an available solution for new composition. Use the current Service catalog for new work; cache VP delivery remains planned. Other contributions in this legacy material await their own review.

# Goal
Declare a narrow, business-named port for caching reputation lookups — never a generic cache interface.

__Applied solutions:__
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/domain/interfaces/{cache-port}.go.create.md.txt|reputation_cache.go (archived source)]]

# Core Principles
- Apply ONE plateau template per file.
- A miss is expressed as `ok = false`, never an error.

# Implementation
```go
// Skill: file-domain-interfaces-reputation-cache
// Plateau: plateau-persistent-service
// Version: 20260917040000

package interfaces

import "context"

// ReputationCache caches CheckReputation results by URL. A miss is
// signaled by ok=false, never an error.
type ReputationCache interface {
	Get(ctx context.Context, url string) (rep Reputation, ok bool, err error)
	Set(ctx context.Context, url string, rep Reputation) error
}
```
Verified against this plateau's own `examples/internal/domain/interfaces/reputation_cache.go` — `go build`/`go vet` clean; exercised by 2 new godog scenarios (cache hit skips the external call, a fresh lookup is written to the cache) plus verified against a real Redis instance in the runtime smoke test.

__Applied solutions:__
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/domain/interfaces/{cache-port}.go.create.md.txt|reputation_cache.go (archived source)]]

# Rules
MUST:
- Never apply several plateau templates per file.
- `Get` returns `(value, ok=false, err=nil)` on a miss — never a sentinel error for "not found."

__Applied solutions:__
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/domain/interfaces/{cache-port}.go.create.md.txt|reputation_cache.go (archived source)]]

# Check list
- [ ] `Get`'s signature returns `(value, ok bool, err error)`, never collapsing the miss case into `err`.

__Applied solutions:__
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/domain/interfaces/{cache-port}.go.create.md.txt|reputation_cache.go (archived source)]]
