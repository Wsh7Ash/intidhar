#!/usr/bin/env bash
set -euo pipefail
python -m unittest discover -s tests -v
if command -v node >/dev/null 2>&1; then
  node --check apps/eoc-dashboard/app.js
  (cd apps/eoc-dashboard && node build.mjs)
fi
echo "Start the demo with: python services/api/app.py"
