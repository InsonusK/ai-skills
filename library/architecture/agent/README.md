# Catalog maintenance tools

These utilities write or propagate catalog/application assets; catalog checks, machine verification inputs and historical audit reports live in [test](../test/README.md). Run tools from the Service implementation root when they accept stack-relative paths; inspect their explicit arguments before applying a historical one-shot migration.

| Retained tool | Purpose |
|---|---|
| `conformance-all/manifest.py` | Write inherited conformance.copy bindings from selected source manifests |
| `conformance-all/propagate.py` | Propagate explicitly selected base changes into descendants |
| `conformance-all/mirror.py` | Mirror selected source/template asset changes |
| `conformance-all/union.py` | Produce shared scenario union text from selected inputs |
| `conformance-all/rewrite_http_steps.py` | Historical HTTP step migration utility |
| `conformance-all/template-sync.sh` | Copy example assets into templates |
| `conformance-all/clean-generated.sh` | Remove generated assets from selected example trees |
| `design-rethink/wave-2/migrate-layouts.py` | Historical client/service layout migration writer |
| `design-rethink/wave-2/normalize-outcomes.py` | Historical API outcome normalization writer |
| `markdown-line-breaks/unwrap.py` | Rewrite artificially wrapped Markdown prose |

These retained tools are not part of the automatic acceptance suite. The [migration inventory](../test/refactoring-low-tasks/after-inventory.json) records their retention explicitly. Historical migrations do not authorize a new application behavior change or legacy retirement.
