# Current architecture scope review — historical evidence

Scope: read-only completion review recorded during the original wave-6 review, before the three low-effort follow-up tasks. This report preserves that checkpoint; it does not assert those tasks are still pending or establish new requirements. No runtime suites were rerun by that review. The current [acceptance task](../../../docs/service/backlog/current-architecture-acceptance.md) owns release requirements and owner acceptance; [workpackages](../../../docs/service/backlog/workpackages.json) owns planning and package boundaries.

## Checked scope and findings


| Requirement | Evidence / verdict | Remaining owner |
|---|---|---|
| Discover declared repository kinds | [Registry](../../../docs/kinds.json) and [index](../../../docs/README.md) declare Service only; CLI is an interface, not another kind | Delivered documentation |
| Feature meaning, hierarchy/dependencies, VP and language coverage | [Feature-map](../../../docs/service/feature-map.md) preserves the reviewed model and explicit partial/unmapped coverage | Delivered documentation; missing delivery context is addressed below |
| Planned/current VPs, covered features, applicability and separate spec/stack status | [VP-map](../../../docs/service/vp-map.md) and [dependency detail](../../../docs/service/vp-dependencies.md) retain conditions, any-of groups and separate example ancestry | Delivered documentation; a planned status is not an implemented capability |
| Architecture decision ownership and history | [Decision index](../../../docs/service/decisions.md) links active owners and replacements | Delivered navigation; metadata normalization remains a post-transition task |
| Contextual, ordered task backlog | [Queue](../../../docs/service/backlog/README.md#queue) has goals/effort/phases, but planned delivery questions lack focused task ownership | [Delivery task context](../../../docs/service/backlog/planned-vp-task-context.md) |
| Logical layers, API client/service split and .NET physical projects | [Base owners](../../../docs/service/base-capabilities.md), shared develop contracts and [wave-2 evidence](../../design-rethink/wave-2/STATUS.md) agree | Delivered rework; cross-module reuse/config is a conditional follow-up |
| Full per-language layout and base-capability view | [Go](../../../docs/service/layouts/go.md), [.NET](../../../docs/service/layouts/dotnet.md), [Python](../../../docs/service/layouts/python.md) cover the current specs and planned placements | Converted and parsed in [PR #331](../../../docs/service/backlog/architecture-diagram-conformance.md); graphical MPE preview remains part of final review |
| Mechanical prevention of incompatible VP placement | [Placement gate and evidence](layout-placement.md) now check actual paths, explicit fixed aliases, application contributors and original edit ownership | [Placement verification](../../../docs/service/backlog/layout-ownership-validation.md) delivered; runtime ordering and automatic application-code integration remain separate |
| Reusable kind, feature-map, VP-map and VP creation procedures | [Authoring entry](../../../authoring/README.md) and [independent applications](../../design-rethink/wave-4/REVIEW.md) cover four procedures and one shared documentation contract | Delivered procedures; their shared diagram input was reconciled in PR #331 |
| Correct classification of data rejected during reconstruction | Go wraps stored domain validation with its original kind; Python directly reconstructs invalid rows and preserves domain-invalid classification | [Invalid loaded data](../../../docs/service/backlog/invalid-loaded-entity.md); .NET requires targeted confirmation |
| Deployment verification matching management readiness port | Four deployment guide templates still curl the API host-port, while probe templates use health-port | [Health port](../../../docs/service/backlog/deployment-health-port.md) |
| Accepted Go in-process notifications joining command UoW | The accepted pending decision is preserved in [VP open questions](../../../docs/service/vp-map.md#open-questions), but Go notification dispatch is absent | [Go notifications](../../../docs/service/backlog/go-notification-uow.md); current command UoW remains delivered |
| Attach/shared-edit and construction-time middleware selection | [Attach investigation](../../attach-rule/REVIEW.md) and [middleware card](../../../docs/service/backlog/middleware-selection.md) are proposals, not approved redesigns | Decide adoption or explicit deferral in their owning cards |

The [machine requirement record](../../design-rethink/wave-6/review.json) binds each reviewed area to sources and one task where action is needed. It checks traceability, not behavioral equivalence or acceptance.


## Result and limitations

The review found 14 spec contracts and 13 stack realizations per language. Counts establish artifact coverage, not full family completion. It identified task-context, Service-root and test/report separation follow-ups and independently owned behavior corrections. Historical runtime evidence was referenced rather than rerun. Diagram parsing did not include graphical MPE inspection. Refer to the current backlog for follow-up state and to [the new run report](../../refactoring-low-tasks/RESULTS.md) for newly executed checks.
