# Refine an existing planned capability

## Input
A reviewed Service catalog already contains common DomainLogic and TestConformance features, variable outbound calls, and a planned ExternalDataCache capability realized by planned vp-cache-data. The owner asks to describe caching external API results. These identities illustrate an existing family; another catalog resolves its own names and contracts.

## Apply
- Find the existing capability and choice before adding records; refine them instead of creating a duplicate cache feature or VP.
- Keep Storage/Cache distinct: it offers a storage mechanism, while ExternalDataCache describes selected external-result caching.
- Preserve the reviewed feature-level Storage and OutboundSync prerequisites and the current VP-level database-capability and api-client-capability prerequisites; do not broaden the DB requirement to any Redis/InMemory store or infer a mandatory transport from an example.
- Preserve Common/TestConformance, unrelated alternative groups and existing identities. Keep spec and each applicable language planned until this cache contract and its realizations have their own verification evidence.
- Retain unresolved composition, cache-key, expiry and stale-answer policies as questions with task context; distinguish application-selected policy from reusable mechanism guarantees.
- Reconcile source records, reciprocal maps, dependency views and planned layouts without silently making a composition decision.

## Verify
The request does not require a new identity because the planned capability already exists. Storage cache readiness alone does not promote external-data caching. The common baseline, reviewed prerequisite scopes and dependency groups survive regeneration; existing HTTP/gRPC implementations do not prove the result-cache VP is delivered.
