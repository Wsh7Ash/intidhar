# Deployment

Local development:

```bash
docker compose -f infra/docker-compose.yml config
docker compose -f infra/docker-compose.yml up --build
```

The Compose stack starts the API and a PostgreSQL container for development
parity. The Python MVP reads deterministic local fixtures; database persistence
is represented by migrations and is ready for the first production hardening
iteration.

Production deployment is not recommended until the roadmap items in
`NOT_FOR_PRODUCTION.md` are resolved.
