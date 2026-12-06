---
name: plateau-persistent-service--package-infrastructure-reputationcache
description: internal/infrastructure/reputationcache package of the plateau-persistent-service plateau
whenToUse: when editing the reputation-cache adapter, or deciding whether new caching code belongs in internal/infrastructure/reputationcache
domain: skill
type: template
plateau: plateau-persistent-service
version: 20260917040000
tags:
  - skill/template/package
  - plateau/plateau-persistent-service
created_by: []
updated: 20261206
---

**Retired cache contribution.** The `solution-cached-db` instructions and their copies below are historical reference, not an available solution for new composition. Use the current Service catalog for new work; cache VP delivery remains planned. Other contributions in this legacy material await their own review.

# Goal
Implement the domain's `ReputationCache` port using Redis.

__Applied solutions:__
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/infrastructure/{cache}/Package.create.md.txt|internal/infrastructure/reputationcache (archived source)]]

# Core Principles
Translates `redis.Nil` into the port's `ok=false` return — never lets a `go-redis` type escape this package.

# Structure
## Repository place
```
internal/
  infrastructure/
    reputationcache/
```
## Package Structure
```
internal/infrastructure/reputationcache/
  store.go      ← Store, see plateau-persistent-service--file-infrastructure-reputationcache-store.skill.md
```

## Directory and file skills
| Directory\|file | Description | Pattern skill |
| --------------- | ----------- | -------------- |
| store.go | `Store` implementing `ReputationCache` via `github.com/redis/go-redis/v9` | [[library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-infrastructure-reputationcache-store.skill.md]] |

# Go Dependencies
| Module | Version constraint | Purpose |
| ------ | ------------------- | ------- |
| github.com/redis/go-redis/v9 | >= 9.22 | Redis client |

# Allowed Dependencies
- `internal/domain/interfaces`
- `github.com/redis/go-redis/v9`

# Rules
MUST:
- Never let `redis.Nil` or any other `go-redis` error type cross this package's boundary.
- Never import a sibling `internal/infrastructure/*` package from here.

__Applied solutions:__
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/infrastructure/{cache}/Package.create.md.txt|internal/infrastructure/reputationcache (archived source)]]

# Check list
- [ ] No `redis.Nil` or `*redis.Client` type appears outside this package.

__Applied solutions:__
- [[library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt|solution-cached-db (archived source)]] - [[library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/infrastructure/{cache}/Package.create.md.txt|internal/infrastructure/reputationcache (archived source)]]
