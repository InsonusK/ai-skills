# Architecture authoring

Reusable procedures for architecture families, capabilities and variation points live here. [Catalog state](../docs/README.md) describes this library's declared families and delivery progress; specs and stack skills describe how to build applications.

## Shared documentation contract

[architecture-documentation](architecture-documentation.skill/architecture-documentation.skill.md) owns the shared output contract. Each procedure below applies it rather than duplicating map, readiness and backlog requirements.

## Procedures

| Skill | Trigger and required result |
|---|---|
| [architecture-kind-create](architecture-kind-create.skill/architecture-kind-create.skill.md) | Admit a justified family with registry entry, maps, backlog and implementation locations |
| [architecture-feature-map-create](architecture-feature-map-create.skill/architecture-feature-map-create.skill.md) | Create a feature-map or add/change a capability, retaining baseline classification, dependencies and coverage |
| [architecture-vp-map-create](architecture-vp-map-create.skill/architecture-vp-map-create.skill.md) | Create a VP-map or admit/change a choice, including applicability and separate spec/stack readiness |
| [architecture-vp-create](architecture-vp-create.skill/architecture-vp-create.skill.md) | Deliver a VP spec or requested stack realizations with verifiable guarantees and integration ownership |

For an existing kind, start from the artifact being changed. Adding a feature does not require a new kind; recording a planned VP does not require implementing it. Kind admission uses both map procedures as sub-steps. VP delivery consumes an admitted choice and updates affected documentation from verification evidence. The procedures resolve paths and languages from their target catalog, so another repository can use them without this library's tooling or directory bindings.

## Current Service transition

The kind-admission procedure includes the agreed [guarded second-kind transition](architecture-kind-create.skill/references/second-kind-transition.md). The [migration card](../docs/service/backlog/second-kind-layout.md) owns execution context and evidence. Remove the temporary instruction after that migration succeeds; the permanent admission procedure remains.
