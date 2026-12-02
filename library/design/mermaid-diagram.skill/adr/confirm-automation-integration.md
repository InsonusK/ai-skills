---
name: confirm-automation-integration
description: Let the user choose whether existing test automation runs Mermaid validation
problem: Diagram validation can introduce a new automation gate beyond the requested diagram work
decision: Ask about CI/CD and test-command integration when those entry points exist, honoring prior authorization
status: accepted
tags:
  - stack
  - concern/documentation
  - concern/documentation/adr
---

# Problem
A repository may already run tests in CI/CD or expose a test command or script. Applying the diagram skill identifies a useful place for permanent validation, but adding that gate changes automation dependencies and execution time. The user must choose whether to include it.

# Selected variant
[[#Confirm integration targets]]

# Searched variants

## Confirm integration targets
**Selected.**

### Description
Identify existing test entry points and ask whether to add the Mermaid validator to CI/CD workflows, test commands/scripts, or both before changing them. Existing authorization for that integration satisfies the requirement; it does not need to be requested again. Running the validator for the current diagram work remains part of the skill's validation rule.

### Benefits
- The user chooses where permanent validation belongs.
- Existing automation prompts a concrete integration proposal.
- Prior authorization avoids repeated confirmation requests.

### Costs
- Unrequested automation integration waits for the user's choice.

## Add the gate automatically

### Description
Wire Mermaid validation into any existing test automation during diagram work.

### Benefits
- Permanent validation is installed immediately.

### Costs
- Changes dependencies, automation behavior and test duration without a user decision.
