#!/usr/bin/env python3
"""Format Python files after Claude Edit/Write when Ruff is available."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

try:
    payload = json.load(sys.stdin)
except Exception:
    sys.exit(0)

file_path = payload.get("tool_input", {}).get("file_path") or payload.get("tool_input", {}).get(
    "path"
)
if not file_path or not str(file_path).endswith(".py"):
    sys.exit(0)
if importlib.util.find_spec("ruff") is None:
    sys.exit(0)

root = Path(os.environ.get("CLAUDE_PROJECT_DIR", Path.cwd())).resolve()
path = Path(file_path)
if not path.is_absolute():
    path = root / path
if not path.exists():
    sys.exit(0)

result = subprocess.run([sys.executable, "-m", "ruff", "format", str(path)], cwd=root, check=False)
sys.exit(result.returncode)
