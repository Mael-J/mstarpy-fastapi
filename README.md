# Albertine Fund API

<p align="center">
  <img src="app/asset/logo_albertine.png" alt="Albertine logo" width="320">
</p>

A FastAPI service that exposes Morningstar fund data and generates downloadable PDF fund factsheets.

## Features

- Fund information and analytics through REST endpoints under `/api/fund`.
- PDF factsheet generation at `/api/fund/factsheet/{code}`.
- OpenAPI documentation at `/docs` and the schema at `/openapi.json`.
- Morningstar data access through the `mstarpy` package.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/) for local dependency management
- Docker (optional, for containerized deployment)

## Run locally

Install the locked dependencies and start the API:

```bash
uv sync --frozen
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
```

Then open <http://localhost:8080/docs> to explore and call the endpoints. The service creates a Morningstar session during application startup; fund data requests therefore depend on Morningstar being reachable.

## Run with Docker

Build and run the container:

```bash
docker build -t mstarpy-api .
docker run --rm -p 8080:8080 mstrapy-api
```

The container listens on port `8080` by default. It also honors the `PORT` environment variable, as used by managed container platforms.

## API examples

Replace `{code}` with the Morningstar fund code accepted by the corresponding endpoint.

```http
GET /api/fund/fund-name/{code}
GET /api/fund/fund-nav/{code}
GET /api/fund/fund-trailing-return/{code}
GET /api/fund/factsheet/{code}
```

For example, against a local server:

```bash
curl -o factsheet.pdf http://localhost:8080/api/fund/factsheet/YOUR_FUND_CODE
```

The factsheet endpoint returns a PDF. To see the complete endpoint catalog, use the interactive API docs at `/docs`.

## Project layout

```text
app/
├── asset/       # Albertine logos used by generated factsheets
├── core/        # Application lifecycle and request dependencies
├── routers/     # FastAPI route definitions and response models
├── services/    # Morningstar data access and PDF reporting
└── main.py      # FastAPI application and OpenAPI configuration
```

## Dependencies

Project dependencies and the Python version requirement are defined in `pyproject.toml`; `uv.lock` pins the resolved dependency versions. The Docker image installs Chromium and its driver for the runtime dependencies used by the application.
