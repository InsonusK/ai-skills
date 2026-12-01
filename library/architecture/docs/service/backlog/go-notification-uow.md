# Deliver the accepted Go notification and unit-of-work contract

Status: Deferred

Workpackage: [wp-go-notifications](README.md#wp-go-notifications)

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

The catalog preserves an accepted 2026-10-17 decision to add Go in-process notifications, the MediatR counterpart, joining the command unit of work. Current Go delivery has no notification dispatcher. This is accepted pending work inside command/transaction capability, not a new selectable VP.

## Sources and scope

- [Recorded accepted work](../vp-map.md#open-questions)
- [Original accepted decision](../../../agent/design-rethink/wave-3/roadmap-source.md#decisions-waiting-for-their-variation-point)
- [Current transaction contract](../../../implementation/service/spec/vp-unit-of-work.skill/vp-unit-of-work.skill.md)
- [Go command/transaction realization](../../../implementation/service/go/vp-unit-of-work-in-go.skill/vp-unit-of-work-in-go.skill.md)

Cover Go notification dispatch and participation in the existing command/UoW lifecycle. Preserve the already implemented command transaction guarantees and do not relabel the whole current UoW realization as undelivered.

## Dependencies and start condition

Start wp-go-notifications on its own branch after wp-refactoring has merged into develop and the owner schedules delivery. The accepted behavior remains valid and does not block refactoring completion. Use the active registration contract; a composition redesign is not a prerequisite unless the chosen notification design actually depends on it.

## Expected result

Implement the accepted in-process notification behavior with an explicit dispatch/ordering/error/cancellation contract and shared transaction participation. Propagate it into owning spec/Go instructions, templates, examples, layout and conformance evidence; define unresolved failure cases before coding rather than creating a standalone notification VP.

## Validation

Exercise multiple subscribers, notification-triggered writes and nested commands, rollback on failure, cancellation and ordering according to the agreed dispatch contract. Run affected Go tests/vet and existing UoW/conformance/attach checks. Record actual results before removing the pending note.

## Open decisions

The missing implementation is explicitly owned by wp-go-notifications; schedule and settle its dispatch details there without reopening accepted transaction participation or claiming it was delivered by refactoring.
