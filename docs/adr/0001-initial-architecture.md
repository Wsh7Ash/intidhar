# ADR 0001: Initial Simulation-First Architecture

## Status

Accepted

## Context

Intidhar needs to be demonstrable without unsafe integrations or private data.

## Decision

Use a local standard-library Python API, static bilingual UI, deterministic
fixtures, OpenAPI, JSON Schema contracts, and Docker Compose. Keep provider
integrations as documented mock adapter seams.

## Consequences

The MVP is easy to run and test locally. It is not a production implementation
of the larger domain stack and must be expanded with reviewed adapters,
persistence, authentication, observability, and security controls.
