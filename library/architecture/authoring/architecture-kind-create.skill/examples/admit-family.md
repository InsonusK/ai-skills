# Admit a family using another catalog root

## Input
A fixture catalog at patterns/ declares one Service kind, with definitions at implementation/service/spec/ and implementation/service/go/. The owner approves a second kind for distributable schema packages: its baseline is a versioned library artifact with compatibility validation, not an application composition root. This is an illustrative fixture, not an admitted kind in this library.

## Apply
Resolve patterns/ and its registry convention. Compare the accepted package baseline with Service; a new language or a CLI interface alone would not justify this split. Select a noncolliding kind identity and documentation root, with planned implementation paths under the fixture catalog convention.

The temporary flat-Service migration guard does not match: Service already uses per-kind implementation roots. Create the new capability and choice maps from the package requirements, preserving Service's records without copying its domain, client or worker assumptions. Register the kind with its README, maps and ordered contextual backlog; keep undelivered package VP states planned.

## Alternate transition input
If the same fixture instead declared only Service at flat spec/ and go/ roots, the temporary guard would match. Inventory and move those roots, repair consumers and prove Service still works before registration. Preserve the target migration card; only when the procedure owner's own catalog completes its transition does that owner remove all active transition instructions from the maintained source and amend the surviving admission ADR. If a required check fails, admission remains incomplete and the instruction stays active.

## Verify
Both kind entries resolve to their own documentation and implementation locations. Neither fixture changes this library's actual registry or introduces a real second kind. No source-library branch names, scripts or required catalog root appear in the new kind's instructions.
