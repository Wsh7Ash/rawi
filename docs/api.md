# API

OpenAPI 3.1 lives at `docs/openapi.yaml`. The standard local endpoints are:

- `GET /health`
- `GET /api/v1/summary`
- `GET /api/v1/samples`
- `POST /api/v1/demo/run`

Project-specific contract endpoints:

- `POST /v1/shows`
- `POST /v1/episodes`
- `POST /v1/media/finalize`
- `GET /v1/jobs/{id}`
- `GET /v1/rss/{showSlug}.xml`
- `GET /v1/discovery`
- `POST /v1/proposals/{id}/vote`

The MVP returns synthetic mock-adapter payloads for contract endpoints that are
not part of the core local demo path. These responses are intentional: they let
client code exercise workflows without connecting to regulated, private, or
unsafe external systems.
