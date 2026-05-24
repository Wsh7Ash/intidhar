# API

OpenAPI 3.1 lives at `docs/openapi.yaml`. The standard local endpoints are:

- `GET /health`
- `GET /api/v1/summary`
- `GET /api/v1/samples`
- `POST /api/v1/demo/run`

Project-specific contract endpoints:

- `POST /v1/observations/mock`
- `GET /v1/hazards/current`
- `POST /v1/alerts`
- `POST /v1/alerts/{id}/evaluate`
- `POST /v1/alerts/{id}/approve-drill`
- `POST /v1/alerts/{id}/simulate-publish`
- `POST /v1/drills`
- `GET /v1/drills/{id}/timeline`

The MVP returns synthetic mock-adapter payloads for contract endpoints that are
not part of the core local demo path. These responses are intentional: they let
client code exercise workflows without connecting to regulated, private, or
unsafe external systems.
