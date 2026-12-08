# Rental Hunter AI

A mobile-first rental search workspace with a reusable configuration model. The public repository contains generic application code and example settings only. Keep household details, credentials, and deployment configuration in a separate private repository.

## Current status

**Starter foundation, not a production rental-data service yet.** This first version provides a FastAPI API, a responsive browser dashboard, transparent preference scoring, Docker-based local startup, and a clean boundary for private household configuration. Live listing-provider integration, scheduled email delivery, persistent database storage, authentication, and production deployment still need to be configured and tested.

## Quick start

Requirements: Docker Engine + Docker Compose.

```bash
cp .env.example .env
docker compose up --build
```

Open http://localhost:8000. API health: http://localhost:8000/api/health.

Without Docker:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Configuration

- `config/defaults.json` contains generic, non-personal defaults.
- Copy `.env.example` to `.env` and set secrets locally.
- Do not commit `.env`, API keys, email credentials, personal addresses, or household-specific search settings.
- The private companion repository is intended to hold private configuration overlays. Do not copy private settings into this public repository.

## Planned integration points

1. Rental listing provider adapter (licensed API; respect provider terms and rate limits).
2. PostgreSQL persistence and migrations.
3. Scheduled refresh and deduplication.
4. Email alerts with unsubscribe and delivery logging.
5. Public-data safety indicators with source, geography, date range, and denominator displayed. Never present an unsupported neighborhood "safety score" as fact.
6. Amenity lookup (for example, OpenStreetMap) with freshness and coverage caveats.
7. Authentication, authorization, backups, monitoring, and HTTPS before public deployment.

## Safety and data quality

Listing availability, pet policies, fees, and amenities can change. Confirm directly with the property manager. A listing that says "pets considered" is not proof that three dogs are accepted. Crime and drug-related datasets measure different things and can be incomplete; display source and reporting period rather than making categorical claims about an area.

## Development

```bash
pytest
```

See [docs/architecture.md](docs/architecture.md) and [docs/deployment.md](docs/deployment.md).

## License

MIT. See [LICENSE](LICENSE).
