---
name: library-layout
description: Where a skill lives in the ai-skills repository — the published catalog in library/ versus this repository's own skills in skills/, testing and DevOps skills each in one directory, and no link between the two folders
whenToUse: when you create, move, rename, or link a skill in the ai-skills repository — under library/ or under skills/
updated: 20261201
tags:
  - stack
  - concern/documentation
adr:
  - adr/local-rules-outside-library.md
  - adr/testing-skills-in-one-directory.md
  - adr/devops-skills-in-one-directory.md
  - adr/architecture-catalog-in-one-directory.md
  - adr/architecture-authoring-and-kind-docs.md
  - adr/develop-skills-in-one-directory.md
---

# Goal
- The skill placed under `library/` when another repository can apply it unchanged, under `skills/` when it holds a rule that is true only of this repository.
- No file under `library/` linking a file under `skills/`; `bash test/check-link-direction.sh` exiting 0.
- Every testing skill under `library/testing/` and every DevOps skill under `library/devops/`, each linking outside its directory only where its rule allows.

# Core Principle
- **Local skills extend the library** - A skill under `skills/` adds this repository's rules on top of `skill-design`; it replaces none of them, and the library does not know it exists.
- **The library ships, skills/ stays** - Other repositories sync `library/` through `ai-skill-manager`, which also installs every skill a selected skill links; `skills/` is synced only here.

# Rule

## MUST

### Library never links skills/
Never link from a file under `library/` to a file under `skills/`. Decision recorded in [[./adr/local-rules-outside-library.md|local-rules-outside-library]].
- Violation: `skill-design` linking `library-layout` "for where the skill goes in this repository".
- Risk: a repository that syncs `library/` gets a link whose target it does not have, and `ai-skill-manager` fails its sync on the missing target.
- Fix: state the repository-specific rule in the local skill and trigger it by `whenToUse`; name a local skill in `library/` only as plain backticked text, never as a link.

### Name library skills, never link them
Refer from a file under `skills/` to a library skill by its name in backticks, never by a link to its file under `library/`.
- Violation: a wikilink or markdown link whose target starts with `library/` inside a skill under `skills/`.
- Risk: `ai-skills.yaml` reads `skills/` as its own source rooted at that folder, so the link leaves the source root and `aism sync` fails; reading both folders as one source instead makes the linked library skills collide with the copies synced from `master`.
- Fix: write `skill-design`; the library skill reaches the agent through the library source, not through a relation of the local skill.

### Repository-only rules go to skills/
Put a rule into a skill under `skills/` when it names this repository's directories, its catalogs, or its tooling setup; keep under `library/` only what another repository can apply unchanged.
- Violation: a rule in `library/design/` that fixes the directory `library/testing/` as the home of testing skills.
- Risk: every repository that syncs the standard loads a rule about directories it does not have.
- Fix: move the rule here or into another skill under `skills/`, with its ADR.

### Keep testing skills together
Place every testing skill under `library/testing/` — a stack-agnostic `{skill-name}` in `core/`, a stack-specific `{skill-name}-in-{stack}` in `{stack}/`, with the `-in-{stack}` suffix even when no base exists — and link from a skill there only to files under `library/testing/`. Decision recorded in [[./adr/testing-skills-in-one-directory.md|testing-skills-in-one-directory]].
- Violation: `cucumber-testing-in-go` under `library/go/test/`, or a testing skill linking a plateau or a catalog solution.
- Risk: testing rules scatter across stack and catalog directories again, and a link out of the directory makes `ai-skill-manager` load an architecture catalog with every testing skill.
- Fix: move the skill into `library/testing/core/` or `library/testing/{stack}/`; name an outside skill as plain backticked text, or move what the testing skill needs into `library/testing/`.

### Keep DevOps skills together
Place every DevOps skill under `library/devops/` — a stack-agnostic `{skill-name}` in `core/`, a stack-specific `{skill-name}-in-{stack}` in `{stack}/` — and link from a skill there outside the directory only to `library/testing/` and `library/design/`. Decision recorded in [[./adr/devops-skills-in-one-directory.md|devops-skills-in-one-directory]].
- Violation: `devops-ci-changes-in-go` under `library/go/devops/`, or a workflow skill linking a plateau.
- Risk: one CI process is read across stack directories again, and a link into a catalog makes `ai-skill-manager` load it with every DevOps skill.
- Fix: move the skill into `library/devops/core/` or `library/devops/{stack}/`; name an outside skill as plain backticked text.

### Keep the architecture catalog together
Place every skill of the new architecture catalog under `library/architecture/` — creation procedures in `authoring/`, kind documentation in `docs/{kind}/`, each kind's VP spec in `implementation/{kind}/spec/` and its `{skill-name}-in-{stack}` in `implementation/{kind}/{stack}/` — and never add one to the old catalogs in `library/{stack}/architecture/` or `library/common-workflow/architecture/design/`. Decisions recorded in [[./adr/architecture-catalog-in-one-directory.md|architecture-catalog-in-one-directory]] and [[./adr/architecture-authoring-and-kind-docs.md|architecture-authoring-and-kind-docs]].
- Violation: `base-plateau-in-go` under `library/go/architecture/`, a new VP added to an old plateau catalog, or reusable kind/map/VP authoring skills moved to `skills/` merely because they operate on an architecture catalog.
- Risk: the rework mixes into catalogs projects still use, or reusable authoring procedures stop being delivered to other repositories.
- Fix: apply `architecture-documentation` for shared catalog documentation requirements and bind its paths here; keep that contract and reusable creation procedures in `library/architecture/authoring/`, with only repository-specific placement/configuration extensions in `skills/`; use `implementation/service/spec/` and `implementation/service/{stack}/` for Service delivery.

### Keep development skills together
Place every new skill about writing application code — layers, decomposition, logging, API and client rules — under `library/develop/`: a stack-agnostic `{skill-name}` in `core/`, a stack-specific `{skill-name}-in-{stack}` in `{stack}/`. Decision recorded in [[./adr/develop-skills-in-one-directory.md|develop-skills-in-one-directory]].
- Violation: `app-layers` added to `library/common-workflow/develop/` or to `library/architecture/implementation/service/spec/`.
- Risk: development rules end up split between the old folder and the new one, and a project cannot take them with one `subpath`.
- Fix: create the skill in `library/develop/core/` or `library/develop/{stack}/`; the skills still in `library/common-workflow/develop/` move there in a later pass.

## SHOULD

### Mirror the library's topic folders
Place a local skill under `skills/{topic}/` using the topic folder name its base skill has under `library/`.

# Check list
- [ ] The skill is under `library/` only if another repository can apply it unchanged; otherwise it is under `skills/`.
- [ ] No file under `skills/` links a file under `library/`; library skills are named in backticks.
- [ ] `bash test/check-link-direction.sh` exits 0 — no file under `library/` links a file under `skills/`.
- [ ] A testing skill lives in `library/testing/core/` (stack-agnostic) or `library/testing/{stack}/` (named `{skill-name}-in-{stack}`), and links only inside `library/testing/`.
- [ ] A DevOps skill lives in `library/devops/core/` (stack-agnostic) or `library/devops/{stack}/` (named `{skill-name}-in-{stack}`), and links outside `library/devops/` only to `library/testing/` and `library/design/`.
- [ ] Reusable architecture authoring procedures remain in `library/architecture/authoring/`, never moved to `skills/`; only repository-specific extensions are local. Kind docs live in `docs/{kind}/`; VP skills use `implementation/{kind}/spec/` and `implementation/{kind}/{stack}/`.
- [ ] A new skill about writing application code lives in `library/develop/core/` or `library/develop/{stack}/`.
- [ ] `skill-design`'s `# Check list` passes for the skill.
