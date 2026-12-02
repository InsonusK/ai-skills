#!/usr/bin/env python3
"""Conformance checks for the diagram-conformance task.

Verifies, inside library/architecture and the two shared diagram rules:
  1. no directory-structure illustration remains as a plain-text fenced block;
  2. the architecture-specific reconciled rules no longer prescribe text trees.

Exits non-zero on any failure. Shared syntax, config and imports are checked by the skill-owned validator via
test/mermaid/check.sh in the repository runner.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
ARCH = ROOT / "library" / "architecture"
RULES = [
    ROOT / "library" / "design" / "mermaid-diagram.skill" / "mermaid-diagram.skill.md",
    ROOT / "library" / "common-workflow" / "architecture" / "design" / "vp-diagrams.skill.md",
]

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
    check_rules_reconciled()
    if failures:
        print(f"diagram conformance FAILED: {len(failures)} problem(s)", file=sys.stderr)
        return 1
    print("diagram conformance ok: no text trees and architecture rules reconciled; shared syntax/config/import checks owned by mermaid-diagram")
    return 0


if __name__ == "__main__":
    sys.exit(main())
