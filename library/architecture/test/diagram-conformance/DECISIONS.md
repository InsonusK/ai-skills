# Decisions log — diagram conformance

> Historical migration/review record. Preserve its original evidence dates and scope; current requirements belong to the owning skills, catalog model and backlog. Relocation does not rerun or certify its historical checks.


One line per choice made during execution. ⚠️ marks a genuine architectural fork escalated to the user.

- 2026-11-30 — Executed although the backlog start condition says "reserved by the owner for another model; do not pick up here": the owner explicitly assigned the task to this agent in the session prompt. Recorded, not re-asked.
- 2026-11-30 — Threshold reading: each tree entry counts as an element, so the `>5 elements → separate .mmd` rule of the mermaid-diagram contract applies per entry. Trees of ≤5 entries stay inline as ```` ```mermaid ```` blocks with the same config frontmatter.
- 2026-11-30 — Sibling-pair lines (`features/  test/`) split into two sibling entries sharing the note; alternative-pair lines (`routes.cs | Services.cs`) stay one entry with `|`.
- 2026-11-30 — No `:::highlight` in converted trees: no source marks an entry for emphasis, and the contract permits highlight only where it carries meaning.
- 2026-11-30 — Mermaid ground truth runs with mermaid 12.4.0 under the gitignored `tmp/` (jsdom shim); graphical preview via Markdown Preview Enhanced is unavailable to this agent and is stated as not verified, per the task's validation rule.
- 2026-11-30 — ASCII flow/call schemes (glossary pages, ADRs) stay untouched: they are flows, not directory structures, and the task preserves the conceptual/example call-flow diagrams.
- 2026-11-30 — The installed contract at `.agents/skills/mermaid-diagram/SKILL.md` (updated 20261128, synced from `library/design/mermaid-diagram.skill/mermaid-diagram.skill.md` on master) is the owner-provided input; the maintained source on this branch is `library/design/mermaid-diagram.skill/mermaid-diagram.skill.md`, which receives the contract content.
