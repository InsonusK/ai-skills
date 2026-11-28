#!/usr/bin/env python3
"""Mechanical checks for the treeview migration (see STATUS.md, checks C1-C4)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCOPE_DIRS = [
    "library/architecture",
    "library/develop",
    "library/devops",
    "library/common-workflow",
    "library/ansible",
]
CONFIG_MARKERS = ("config:", "treeView:", "showIcons:", "labelColor", "lineColor")

# Out-of-scope diagrams that legitimately keep tree-like characters:
# dependency-arrow ADR diagram (not a directory structure).
C1_ALLOWLIST = {
    "library/develop/dotnet/app-layers-in-dotnet.skill/adr/commands-project-and-service-interfaces.md",
}

failures = []


def md_files():
    for d in SCOPE_DIRS:
        yield from sorted((ROOT / d).rglob("*.md"))


def fenced_blocks(text):
    return re.findall(r"```([\w-]*)\n(.*?)```", text, re.S)


def check_no_box_drawing():
    for f in md_files():
        rel = str(f.relative_to(ROOT))
        if rel in C1_ALLOWLIST:
            continue
        text = f.read_text(encoding="utf-8")
        for i, (_, body) in enumerate(fenced_blocks(text)):
            if any(c in body for c in "├└"):
                failures.append(f"C1 {rel} block{i}: box-drawing characters in a fenced block")


def looks_like_tree(body):
    lines = [l for l in body.split("\n") if l.strip()]
    if len(lines) < 4:
        return False
    hits = [l for l in lines if re.match(r"^\s{2,}[\w{}.@-]+(\.\w+|/)?(\s+#.*)?$", l)]
    return len(hits) >= 4 and len(hits) >= len(lines) * 0.6


def check_no_plain_trees():
    for f in md_files():
        text = f.read_text(encoding="utf-8")
        for i, (lang, body) in enumerate(fenced_blocks(text)):
            if lang not in ("", "text", "txt", "plaintext"):
                continue
            if looks_like_tree(body):
                failures.append(f"C2 {f.relative_to(ROOT)} block{i}: plain-indented tree left unconverted")


def treeview_sources():
    for f in md_files():
        text = f.read_text(encoding="utf-8")
        for i, (lang, body) in enumerate(fenced_blocks(text)):
            if lang == "mermaid" and "treeView-beta" in body:
                yield f, f"block{i}", body
    for d in SCOPE_DIRS:
        for f in sorted((ROOT / d).rglob("*.mmd")):
            body = f.read_text(encoding="utf-8")
            if "treeView-beta" in body:
                yield f, f.name, body


def check_treeview_config():
    for f, label, body in treeview_sources():
        missing = [m for m in CONFIG_MARKERS if m not in body]
        if missing:
            failures.append(f"C3 {f.relative_to(ROOT)} {label}: treeView diagram missing config markers {missing}")


def check_imports_resolve():
    for f in md_files():
        text = f.read_text(encoding="utf-8")
        # only standalone embed lines; @import quoted inside prose/backticks is an example, not an embed
        for m in re.finditer(r'^\s*@import\s+"([^"]+)"\s*\{as="mermaid"\}\s*$', text, re.M):
            target = (f.parent / m.group(1)).resolve()
            if not target.exists():
                failures.append(f"C4 {f.relative_to(ROOT)}: @import target missing: {m.group(1)}")


check_no_box_drawing()
check_no_plain_trees()
check_treeview_config()
check_imports_resolve()

if failures:
    print("\n".join(failures))
    sys.exit(1)

mmd = subprocess.run(
    ["git", "diff", "--name-only", "--diff-filter=ACM", "origin/develop", "--", "*.mmd"],
    capture_output=True, text=True, cwd=ROOT,
).stdout.split()
changed_md = subprocess.run(
    ["git", "diff", "--name-only", "--diff-filter=ACM", "origin/develop", "--", "library"],
    capture_output=True, text=True, cwd=ROOT,
).stdout.split()
targets = [f for f in mmd + changed_md if f.endswith((".mmd", ".md"))]
if targets:
    print("changed-files:", " ".join(targets))
print("textual checks OK")
