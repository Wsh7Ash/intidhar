$ErrorActionPreference = "Stop"
python -m unittest discover -s tests -v
if (Get-Command node -ErrorAction SilentlyContinue) {
  node --check "apps/eoc-dashboard/app.js"
  Push-Location "apps/eoc-dashboard"
  node build.mjs
  Pop-Location
}
if (Get-Command docker -ErrorAction SilentlyContinue) {
  docker compose -f infra/docker-compose.yml config | Out-Null
}
