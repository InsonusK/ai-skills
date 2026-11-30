#!/usr/bin/env python3
"""Conformance checks for the diagram-conformance task.

Verifies, inside library/architecture and the two shared diagram rules:
  1. no directory-structure illustration remains as a plain-text fenced block;
  2. every treeView-beta diagram (separate .mmd or inline block) carries the
     mandatory config frontmatter block;
  3. every @import of a diagrams/*.mmd file resolves;
  4. the reconciled rules no longer prescribe text trees.

Exits non-zero on any failure. Mermaid parsing of changed .mmd files is run
separately via tmp/parse-mermaid.mjs (mermaid 12.4.0) and is not duplicated here.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
ARCH = ROOT / "library" / "architecture"
RULES = [
    ROOT / "library" / "common-workflow" / "mermaid-diagram.skill.md",
    ROOT / "library" / "common-workflow" / "architecture" / "design" / "vp-diagrams.skill.md",
]

CONFIG_RE = re.compile(
    r"config:\s*\n\s*treeView:\s*\n\s*showIcons:\s*true\s*\n\s*themeVariables:\s*\n\s*treeView:\s*\n"
    r"\s*labelColor:\s*'#888'\s*\n\s*lineColor:\s*'#999'"
)
IMPORT_RE = re.compile(r'@import "(\./diagrams/[^"]+\.mmd)"')
FENCE_RE = re.compile(r"```(\w*)\n(.*?)```", re.S)

failures = []


def fail(msg):
    failures.append(msg)
    print(f"   ERROR {msg}", file=sys.stderr)


PATH_TOKEN_RE = re.compile(r"[\w{}\[\]().,-]+/[\w{}\[\]()./,-]*")


def looks_like_text_tree(body):
    lines = [l for l in body.splitlines() if l.strip()]
    if any("├──" in l or "└──" in l for l in lines):
        return True
    # flow/call schemes (arrows) are not directory trees
    if any("→" in l or "►" in l or "▲" in l or "▼" in l for l in lines):
        return False
    indented = [l for l in lines if l.startswith(" ")]
    slashed = [
        l
        for l in indented
        if not l.lstrip().startswith(("//", "#")) and PATH_TOKEN_RE.search(l)
    ]
    return len(indented) >= 3 and len(slashed) >= 3


def check_no_text_trees():
    for path in sorted(ARCH.rglob("*.md")):
        text = path.read_text()
        for lang, body in FENCE_RE.findall(text):
            if lang in ("mermaid",):
                continue
            if looks_like_text_tree(body):
                fail(f"{path.relative_to(ROOT)} still holds a plain-text directory tree")


def check_treeview_config():
    for path in sorted(ARCH.rglob("*.mmd")):
        text = path.read_text()
        if "treeView-beta" in text and not CONFIG_RE.search(text):
            fail(f"{path.relative_to(ROOT)} lacks the mandatory config block")
    for path in sorted(ARCH.rglob("*.md")):
        text = path.read_text()
        for lang, body in FENCE_RE.findall(text):
            if lang == "mermaid" and "treeView-beta" in body and not CONFIG_RE.search(body):
                fail(f"{path.relative_to(ROOT)} holds an inline treeView-beta without the config block")


def check_imports_resolve():
    for path in sorted(ARCH.rglob("*.md")):
        text = path.read_text()
        for target in IMPORT_RE.findall(text):
            if "{" in target:
                continue
            if not (path.parent / target).is_file():
                fail(f"{path.relative_to(ROOT)} imports missing {target}")


def check_rules_reconciled():
    prescriptions = ("text tree in a code block", "stay text trees", "keep a text tree")
    for rule in RULES:
        text = rule.read_text()
        lowered = text.lower()
        for phrase in prescriptions:
            if phrase in lowered:
                fail(f"{rule.relative_to(ROOT)} still prescribes text trees: {phrase!r}")
        if "treeView-beta" not in text:
            fail(f"{rule.relative_to(ROOT)} does not require treeView-beta diagrams")


def main():
    check_no_text_trees()
    check_treeview_config()
    check_imports_resolve()
    check_rules_reconciled()
    if failures:
        print(f"diagram conformance FAILED: {len(failures)} problem(s)", file=sys.stderr)
        return 1
    print("diagram conformance ok: no text trees, config blocks present, imports resolve, rules reconciled")
    return 0


if __name__ == "__main__":
    sys.exit(main())
