# Deliver the accepted Go notification and unit-of-work contract

Status: Needs decision

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

The catalog preserves an accepted 2026-10-17 decision to add Go in-process notifications, the MediatR counterpart, joining the command unit of work. Current Go delivery has no notification dispatcher. This is accepted pending work inside command/transaction capability, not a new selectable VP.

## Sources and scope

- [Recorded accepted work](../vp-map.md#open-questions)
- [Original accepted decision](../../../agent/design-rethink/wave-3/roadmap-source.md#decisions-waiting-for-their-variation-point)
- [Current transaction contract](../../../spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md)
- [Go command/transaction realization](../../../go/vp-unit-of-work-in-go.skill/vp-unit-of-work-in-go.skill.md)

Cover Go notification dispatch and participation in the existing command/UoW lifecycle. Preserve the already implemented command transaction guarantees and do not relabel the whole current UoW realization as undelivered.

## Dependencies and start condition

The accepted behavior remains valid; the owner must decide whether its delivery is required before current-catalog acceptance or explicitly scheduled later. If included, coordinate registration with attach/middleware decisions.

## Expected result

Implement the accepted in-process notification behavior with an explicit dispatch/ordering/error/cancellation contract and shared transaction participation. Propagate it into owning spec/Go instructions, templates, examples, layout and conformance evidence; define unresolved failure cases before coding rather than creating a standalone notification VP.

## Validation

Exercise multiple subscribers, notification-triggered writes and nested commands, rollback on failure, cancellation and ordering according to the agreed dispatch contract. Run affected Go tests/vet and existing UoW/conformance/attach checks. Record actual results before removing the pending note.

## Open decisions

The missing implementation must have an explicit release-scope disposition; do not silently defer an accepted requirement or reopen its accepted transaction participation.
