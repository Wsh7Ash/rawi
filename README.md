# Rawi

Creator-controlled podcast publishing and cooperative discovery infrastructure.

LOCAL DEMO MEDIA ONLY - COMMUNITY GOVERNANCE SANDBOX

## Mission and Scope

Rawi is a runnable MVP for podcast hosting and cooperative governance. It demonstrates one safe,
synthetic vertical slice: local API, deterministic domain logic, seeded demo
data, a bilingual English/Arabic interface with RTL support, tests, OpenAPI,
Docker Compose, and documentation for responsible expansion.

```mermaid
flowchart LR
  User[Operator or analyst] --> UI[web static UI]
  UI --> API[Local Python API]
  API --> Core[Domain invariants and demo adapters]
  Core --> Data[Synthetic fixtures]
  API --> Contracts[OpenAPI and JSON Schema]
  API -. future adapter .-> External[Reviewed sandbox or public integrations]
```

## MVP Features

- Synthetic seed data in `data/samples/seed.json`.
- Local HTTP API with `/health`, `/api/v1/summary`, `/api/v1/samples`, and `/api/v1/demo/run`.
- Project-specific domain checks covered by unit tests.
- Static bilingual UI in `apps/web` with Arabic RTL toggle.
- Database migration sketch in `services/api/migrations/001_initial.sql`.
- Docker Compose development stack in `infra/docker-compose.yml`.
- OpenAPI 3.1 at `docs/openapi.yaml` and JSON Schema contracts in `docs/schemas/`.

## Prerequisites

| Tool | Purpose |
| --- | --- |
| Python 3.12+ | API and tests |
| Node.js 20+ | Static UI syntax check/build |
| Docker Compose | Local container validation |
| GitHub CLI | Optional publishing and roadmap issues |

## One-Command Local Setup

```bash
./scripts/bootstrap.sh
```

On Windows PowerShell:

```powershell
./scripts/verify.ps1
python services/api/app.py
```

Then open <http://localhost:8000>.

## Environment Variables

Copy `.env.example` or `infra/env/.env.example`. The MVP only uses `PORT`,
`APP_ENV`, and a placeholder `DATABASE_URL` for local development.

## API Examples

```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/summary
curl -X POST http://localhost:8000/api/v1/demo/run -H "Content-Type: application/json" -d '{"synthetic":true}'
```

Project contract endpoints:

- `POST /v1/shows`
- `POST /v1/episodes`
- `POST /v1/media/finalize`
- `GET /v1/jobs/{id}`
- `GET /v1/rss/{showSlug}.xml`
- `GET /v1/discovery`
- `POST /v1/proposals/{id}/vote`

## Tests

```bash
python -m unittest discover -s tests -v
node --check apps/web/app.js
```

## Privacy, Safety, and Compliance

This repository ships synthetic data only. Real integrations must be reviewed
for legality, consent, privacy, data minimization, security monitoring, and
operator training before any deployment. See `NOT_FOR_PRODUCTION.md` and
`docs/security-privacy.md`.

## Roadmap

- ActivityPub discovery adapter
- verified RSS validator integration
- transcript adapter
- storage pinning policy
- governance constitution draft
- accessibility audit

## Contributing

Read `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, and the Arabic
quick start at `docs/ar/QUICKSTART.md`.

## License

Apache-2.0. See `LICENSE`.
