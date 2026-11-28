# Architecture authoring

This section owns procedures for describing architectural families, capabilities and reusable variation points. It is separate from [catalog state](../docs/README.md) and from the specs/stack skills that build an application. The directory name is `authoring`, as agreed, to avoid confusion with UI design.

## Shared documentation contract

[architecture-documentation](architecture-documentation.skill/architecture-documentation.skill.md) defines the reusable requirements for kind discovery, the two maps, readiness, backlog context/order/effort and consistency checks. Its ADR owns the shared approach; repository layout guidance only binds the contract to local paths. The four creation procedures below apply this contract rather than independently restating it.

## Procedure contracts

The following four skills are planned; this page defines their agreed scope. The names use an architecture prefix to avoid collisions with old map-authoring skills while the legacy catalog remains supported.

| Skill | Required result |
|---|---|
| `architecture-kind-create` | A justified new kind, registry entry, kind documentation/maps/backlog, implementation locations and checks |
| `architecture-feature-map-create` | A capability model with meaning, common/variable classification, typed dependencies, VP mapping and per-language coverage |
| `architecture-vp-map-create` | Choice questions and alternatives, covered features, applicable languages, independent spec/stack readiness and evidence |
| `architecture-vp-create` | A complete spec and selected stack realizations, scenarios, diagrams, settings/errors, owned paths and verified readiness |

The [authoring task](../docs/service/backlog/authoring-skills.md) creates these skills after the linked documentation shape has been reviewed. It must reuse skill-design/content/tags, ADR and code-delivery standards rather than duplicate them.

## Temporary second-kind transition

`architecture-kind-create` must initially include one guarded transition: before adding the second kind, if Service still uses flat `spec/` and `{stack}/` roots, move them to `implementation/service/spec/` and `implementation/service/{stack}/`, repair links/manifests/sync selections and validate consumers. New kinds then use `implementation/{kind}/`.

After that transition passes validation, remove the temporary condition from the skill in the same migration change; future agents should load only the permanent kind-admission procedure. The [migration card](../docs/service/backlog/second-kind-layout.md) retains historical context and acceptance evidence.
