#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

PYTHON="${PYTHON:-python3}"

if command -v bun >/dev/null 2>&1; then
  bun test tests/
else
  echo "bun not found: skipping Bun consumer tests (CI installs Bun 1.4.2)" >&2
fi

"$PYTHON" -m pytest -q tests/test_repository_contract.py
"$PYTHON" scripts/render_manuscript.py --root . --formats md,html
"$PYTHON" scripts/render_manuscript.py --root . --check
"$PYTHON" scripts/check_versioning.py
