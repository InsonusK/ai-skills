# Move implementations before admitting the second kind

Status: Deferred

Workpackage: [wp-second-kind-layout](README.md#wp-second-kind-layout)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner approved retaining flat spec/{stack} paths while Service is the only kind, then moving Service implementations before adding another family. The transition instruction is temporary and must leave architecture-kind-create afterwards.

## Sources and scope

- [Kind registry](../../kinds.json)
- [Authoring contract](../../../authoring/README.md)
- [Current specs](../../../spec)
- [Current Go realizations](../../../go)

## Dependencies and start condition

Trigger: a justified second kind is being admitted and Service implementations are still at flat roots. This is not triggered by adding a language, CLI interface or optional VP.

## Expected result

Move spec to implementation/service/spec and each current {stack} to implementation/service/{stack}. Preserve behavior; repair relative/root links, namespace/check tooling, templates, attach.allow, conformance.copy, docs/registry and consumers or skill selections. Place the new kind under implementation/{kind}. After successful verification, remove the one-time transition condition from architecture-kind-create in the same change; retain this card as history.

## Validation

Require no unresolved references to the old implementation roots, unchanged template/conformance contracts, passing applicable runtime and repository checks, and valid kind registry/navigation. Test subsequent kind admission without a second Service move.

## Open decisions

The destination layout and removal of the temporary condition are agreed. The second kind scope and its own features are not yet defined.
