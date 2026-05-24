# Intidhar Initial MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the local synthetic Intidhar MVP requested in the repository prompt.

**Architecture:** Use a deterministic Python domain module, a minimal HTTP API, static bilingual UI, synthetic fixtures, contract docs, tests, and Docker Compose.

**Tech Stack:** Python standard library, Node syntax checks, Docker Compose, GitHub Actions.

---

### Task 1: Domain Invariants

**Files:**
- Create: `services/api/core.py`
- Test: `tests/test_domain.py`

- [x] Write tests for the domain invariants named in the project prompt.
- [x] Implement deterministic pure functions using synthetic fixtures.
- [x] Run `python -m unittest discover -s tests -v`.

### Task 2: Local Demo API and UI

**Files:**
- Create: `services/api/app.py`
- Create: `apps/eoc-dashboard/index.html`
- Create: `apps/eoc-dashboard/app.js`
- Create: `apps/eoc-dashboard/styles.css`

- [x] Serve health, summary, sample data, and demo-run endpoints.
- [x] Render English/Arabic UI with RTL direction toggle.
- [x] Run `node --check apps/eoc-dashboard/app.js`.

### Task 3: Documentation, CI, and Containers

**Files:**
- Create: `README.md`
- Create: `docs/openapi.yaml`
- Create: `infra/docker-compose.yml`
- Create: `.github/workflows/ci.yml`

- [x] Document setup, safety, API, data model, roadmap, and Arabic quick start.
- [x] Add CI equivalent checks.
- [x] Add Docker Compose config for local development.
