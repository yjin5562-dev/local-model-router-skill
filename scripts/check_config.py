#!/usr/bin/env python3
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"(api[_-]?key|secret|token|password)\s*=\s*[^\\s#]+", re.I),
    re.compile(r"Bearer\s+[A-Za-z0-9._-]{20,}", re.I),
]

hits = []
for path in ROOT.rglob("*"):
    if path.is_dir() or any(part in {".git", "node_modules", "__pycache__"} for part in path.parts):
        continue
    try:
        text = path.read_text(errors="ignore")
    except OSError:
        continue
    for i, line in enumerate(text.splitlines(), 1):
        if any(p.search(line) for p in PATTERNS):
            hits.append(f"{path}:{i}: {line[:120]}")

if hits:
    print("Potential secret hits:")
    print("\n".join(hits))
    sys.exit(1)
print("No obvious secret patterns found.")
