---
name: plain-language-in-adrs
description: Require concrete, one-thought sentences in ADRs so the problem and the decision are grasped in one read.
problem: Agent-written ADRs arrive as dense abstract prose — several thoughts per sentence, abstract nouns instead of facts, passive voice hiding the actor — so a reader cannot tell what was wrong or what is decided. Where does the readability bar live?
decision: Add a MUST rule to adr-create requiring one thought per sentence, concrete terms, active voice, and bullet lists for enumerations of three or more items.
status: accepted
tags:
  - stack
  - concern/documentation
  - concern/documentation/adr
---

# Problem
ADRs written by agents often read as dense, abstract prose: several thoughts packed into one sentence, abstract nouns like "evidence" or "delegated choice" instead of the concrete fact, and passive voice hiding the actor. A reader cannot tell what was actually wrong or what is decided without re-reading every paragraph, so the ADR fails its purpose of making the decision revisit-able.

# Selected variant
**Selected variant:** [[#Readability rule in adr-create]]

# Searched variants

## Readability rule in adr-create

**Selected.**

### Description
Add a MUST rule to adr-create.skill.md requiring one thought per sentence, concrete terms instead of abstract nouns, active voice, and bullet lists for enumerations of three or more items.

### Benefits
- Every ADR written from the skill inherits the bar; there is no separate document to discover.
- The rule carries Violation/Risk/Fix examples, matching the skill's format.
- The skill's check list points the author at the same bar.

### Costs
- The rule polices prose style, which the ADR conformance script cannot verify automatically.

## Style guidance only in skill-content

### Description
Keep readability guidance in the shared skill-content skill and let ADRs follow it implicitly.

### Benefits
- One place for all prose rules; no duplication.

### Costs
- skill-content governs skill files, not ADRs; an agent writing an ADR never loads it.
- An ADR is read by a maintainer deciding whether to revisit a decision — a different audience than a skill file, with its own bar.

## Fix unclear ADRs case by case

### Description
Rewrite an unclear ADR when one is found, without a global rule.

### Benefits
- No rule to maintain.

### Costs
- New ADRs keep arriving with the same flaw; the review effort repeats forever.
- Nothing tells the authoring agent what "clear" means before it writes.
