#!/usr/bin/env bash
set -euo pipefail
python -m unittest discover -s tests -v
if command -v node >/dev/null 2>&1; then
  node --check apps/eoc-dashboard/app.js
  (cd apps/eoc-dashboard && node build.mjs)
fi
if command -v docker >/dev/null 2>&1; then
  docker compose -f infra/docker-compose.yml config >/dev/null
fi
