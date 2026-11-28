# Temporary second-kind Service layout transition

Evaluate this instruction relative to the target catalog root, never relative to the checkout that supplied this skill. It applies only when a second kind has been justified, the registry currently declares only Service, and Service implementations still occupy flat spec/ and {stack}/ roots. Adding a language, CLI interface or VP does not trigger it. A catalog already using per-kind implementation roots skips it.

Before registering the second kind:

1. Inventory actual Service spec/stack roots and consumers; move spec/ to implementation/service/spec/ and each existing {stack}/ to implementation/service/{stack}/, preserving behavior and identifiers.
2. Repair relative/root links, registry paths, manifests and sync selections, attach/conformance/template bindings, validation tooling, examples and layout documentation; update consumers rather than leaving unresolved old roots.
3. Put the new kind implementations under implementation/{kind}/spec/ and implementation/{kind}/{stack}/, with absent deliveries still explicitly planned.
4. Run target reference/sync checks and the appropriate affected runtime checks; confirm the existing Service family still works and subsequent admissions need no second Service move.
5. Retain migration context and verification evidence in the target catalog's owning backlog card; a consumer migration completes that target's transition and does not retire a shared procedure on behalf of other catalogs.

This temporary instruction is not a permanent requirement for every catalog to have a Service kind or these historical flat roots.

## Retirement by the procedure owner

When the catalog maintained by the procedure owner completes its own agreed transition, remove this temporary rule/reference and every active instructional mention from the maintained source in the same migration change, including its checklist, Core Principle wording, README and worked example. Amend the still-active admission ADR to describe the surviving permanent decision; retain transition history in its migration card. Do not rewrite the historical rationale to pretend the transition never existed.

A generated consumer copy is not the maintained source. Consumers already using per-kind roots simply skip the guard; their successful migration does not authorize editing the shared owning repository or deleting its instruction prematurely.
