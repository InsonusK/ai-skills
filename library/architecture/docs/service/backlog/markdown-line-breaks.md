# Remove artificial Markdown prose wrapping

Status: Ready

[Backlog index](README.md#queue) · [Shared execution guidance](README.md#taking-a-task)

## Context

Origin: the owner reviewing PR #319 noticed that prose was split at a preferred source line width rather than at meaningful boundaries. This wrapping was an authoring habit, not a requirement of the applied skills. The owner requested a separate cleanup task and explicitly excluded reformatting existing prose from the current change.

## Sources and scope

- [Architecture documentation](../../README.md)
- [Authoring procedure contracts](../../../authoring/README.md)
- [Catalog generator](../../../agent/design-rethink/wave-3/catalog.py)

Start with Markdown prose under library/architecture and its generated views. Inspect owning source templates/generator strings so regeneration preserves the correction. A repository-wide cleanup or unrelated legacy-catalog rewrite requires its own explicit scope.

## Dependencies and start condition

Can start independently after this task is recorded. Keep this mechanical cleanup separate from semantic architecture edits; do not reformat existing prose while adding the task or effort column.

## Expected result

Use one physical line per prose paragraph unless a line break has a semantic purpose. Preserve blank lines between paragraphs, list structure/indentation, table rows, frontmatter, code fences and their exact contents, imports, deliberate Markdown hard breaks and diagrams. Do not introduce a fixed-width wrapping rule. Update source generators/templates with any generated Markdown changes so regeneration does not restore artificial wrapping.

## Validation

Review a whitespace-focused diff, verify rendered paragraph/list/table structure and ensure code/frontmatter/fenced content is unchanged. Regenerate affected views and run link/anchor, model freshness and repository documentation checks. No architecture or implementation behavior should change.

## Open decisions

The owner chose semantic paragraph boundaries over source-width wrapping. Only newly discovered scope outside the architecture section or ambiguous deliberate line breaks require clarification; do not broaden this task into a general style rewrite.
