#!/usr/bin/env python3
"""Independent consumer fixtures. Each failure assertion checks a diagnostic too."""
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
import shutil
VALIDATOR = ROOT / 'test/tmp/mermaid/validate.mjs'
shutil.copyfile(ROOT / 'library/design/mermaid-diagram.skill/scripts/validate.mjs', VALIDATOR)
CONFIG = "---\nconfig:\n  treeView:\n    showIcons: true\n  themeVariables:\n    treeView:\n      labelColor: '#888'\n      lineColor: '#999'\n---\n"
CASES = [
    ('flow', '```mermaid\nflowchart TD\n A-->B\n```', None),
    ('sequence', '```mermaid\nsequenceDiagram\n autonumber\n A->>+B: request\n B-->>-A: response\n```', None),
    ('tree', '```mermaid\n' + CONFIG + 'treeView-beta\n src/\n  a.py\n```', None),
    ('illustration', '```example\n@import "./diagrams/not-real.mmd" {as="mermaid"}\n```\n`@import "missing.mmd"`', None),
    ('malformed', '```mermaid\nflowchart TD\n A-->(\n```', 'FAIL'),
    ('missing-import', '@import "./diagrams/missing.mmd" {as="mermaid"}', 'missing'),
    ('missing-config', '```mermaid\ntreeView-beta\n src/\n  a.py\n```', 'treeView requires'),
    ('wrong-config', '```mermaid\n' + CONFIG.replace("'#888'", "'#000'") + 'treeView-beta\n src/\n```', 'treeView requires'),
    ('large-flow', '```mermaid\nflowchart TD\n A-->B-->C-->D-->E-->F\n```', 'large inline'),
    ('large-sequence', '```mermaid\nsequenceDiagram\n autonumber\n A->>+B: a\n B->>C: b\n C->>D: c\n B-->>-A: d\n```', 'large inline'),
    ('unnumbered', '```mermaid\nsequenceDiagram\n A->>+B: call\n B-->>-A: reply\n```', 'sequence steps'),
    ('inactive', '```mermaid\nsequenceDiagram\n autonumber\n A->>B: call\n```', 'lifeline activation'),
    ('comment-activation', '```mermaid\nsequenceDiagram\n autonumber\n %% fake ->>+ and ->>-\n A->>B: call\n```', 'lifeline activation'),
    ('fence-attributes', '```mermaid title=example\nflowchart TD\n A-->(\n```', 'FAIL'),
    ('numbered-note', '```mermaid\nsequenceDiagram\n A->>+B: 1. call\n Note over B: processing\n B-->>-A: 2. reply\n```', None),
    ('bad-fence', '```mermaid\nflowchart TD\n A-->B', 'unclosed'),
]
with tempfile.TemporaryDirectory(prefix='mermaid-independent-') as folder:
    consumer = Path(folder)
    for name, text, failure in CASES:
        target = consumer / f'{name}.md'
        target.write_text(text)
        result = subprocess.run(['node', str(VALIDATOR), '--root', folder, target.name], capture_output=True, text=True)
        assert (result.returncode != 0) == (failure is not None), (name, result.stdout, result.stderr)
        if failure:
            assert failure in result.stderr, (name, result.stderr)
        print('PASS', name)
    (consumer / 'diagrams').mkdir()
    (consumer / 'diagrams/large.mmd').write_text('flowchart TD\n A-->B-->C-->D-->E-->F\n')
    (consumer / 'owner.md').write_text('@import "./diagrams/large.mmd" {as="mermaid"}\n')
    result = subprocess.run(['node', str(VALIDATOR), '--root', folder, 'owner.md'], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    crlf = consumer / 'diagrams/crlf.mmd'
    crlf.write_bytes((CONFIG + 'treeView-beta\n src/\n  file.py\n').replace('\n', '\r\n').encode('utf-8'))
    result = subprocess.run(['node', str(VALIDATOR), '--root', folder, 'diagrams/crlf.mmd'], capture_output=True, text=True)
    assert result.returncode == 0, ('Windows CRLF standalone treeView', result.stderr)
    (consumer / 'large.mmd').write_text('flowchart TD\n A-->B-->C-->D-->E-->F\n')
    result = subprocess.run(['node', str(VALIDATOR), '--root', folder, 'large.mmd'], capture_output=True, text=True)
    assert result.returncode != 0 and 'large standalone' in result.stderr
    (consumer / 'bad.txt').write_text('input')
    result = subprocess.run(['node', str(VALIDATOR), '--root', folder, 'bad.txt'], capture_output=True, text=True)
    assert result.returncode != 0 and 'unsupported input' in result.stderr
    result = subprocess.run(['node', str(VALIDATOR)], capture_output=True, text=True)
    assert result.returncode != 0
print('PASS independent consumer embeds, unsupported input and empty invocation')
