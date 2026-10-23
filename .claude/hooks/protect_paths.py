#!/usr/bin/env python3
"""Block Claude mutations to secrets and protected raw/snapshot data paths."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

try:
    payload = json.load(sys.stdin)
except Exception:
    sys.exit(0)

root = Path(os.environ.get("CLAUDE_PROJECT_DIR", Path.cwd())).resolve()
tool_name = str(payload.get("tool_name", ""))
tool_input = payload.get("tool_input", {}) or {}

blocked_exact = {".env", ".env.local", ".env.production", ".env.development"}
blocked_prefixes = ("data/raw/", "data/snapshots/")
blocked_names = {"id_rsa", "id_ed25519", "credentials.json", "secrets.json"}


def protected(rel: str, name: str) -> bool:
    rel = rel.replace("\\", "/").lstrip("./")
    return rel in blocked_exact or rel.startswith(blocked_prefixes) or name in blocked_names


def block(message: str) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(2)


if tool_name in {"Edit", "Write"}:
    file_path = tool_input.get("file_path") or tool_input.get("path")
    if not file_path:
        sys.exit(0)
    path = Path(str(file_path))
    path = (root / path).resolve() if not path.is_absolute() else path.resolve()
    try:
        rel = path.relative_to(root).as_posix()
    except ValueError:
        sys.exit(0)
    if protected(rel, path.name):
        block(
            f"Blocked direct edit to protected path: {rel}. Use permitted fixtures/manifests "
            "or an explicit user-approved data workflow instead."
        )
    sys.exit(0)

if tool_name == "Bash":
    command = str(tool_input.get("command", ""))
    normalized = command.replace("\\", "/")
    # Allow harmless reads/listing, but block common shell mutation patterns when a
    # protected path is mentioned. This complements (not replaces) Claude's own
    # permission controls.
    mentions_protected = any(
        token in normalized
        for token in [
            ".env",
            "data/raw",
            "data/snapshots",
            "credentials.json",
            "secrets.json",
            "id_rsa",
            "id_ed25519",
        ]
    )
    mutation_pattern = re.compile(
        r"(^|[;&|]\s*)(rm|mv|cp|install|truncate|touch)\b|"
        r"\btee\b|\bsed\s+-i\b|\bperl\s+-i\b|"
        r"(?:^|\s)(?:>|>>)(?:\s|$)|"
        r"\b(open|write_text|write_bytes)\s*\(",
        flags=re.I,
    )
    if mentions_protected and mutation_pattern.search(normalized):
        block(
            "Blocked Bash mutation involving a protected secret/raw-data path. "
            "Use data/cache, processed data, synthetic fixtures, or an explicit user-approved workflow."
        )

sys.exit(0)
