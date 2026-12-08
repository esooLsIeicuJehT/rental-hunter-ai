# Architecture

## Starter layout

- FastAPI serves the JSON API and responsive static PWA shell.
- Preference scoring is deterministic and returns reasons.
- Generic public defaults are separated from private household configuration.
- Docker Compose provides a reproducible local container.

## Production target

- Managed PostgreSQL for listings, saved searches, alert history, and audit events.
- Provider adapter for a licensed rental listings API. Do not scrape sites in ways that violate terms.
- Background worker/scheduler for refresh, deduplication, stale-listing expiry, and email delivery.
- Authentication and role-based access before exposing family data.
- Secret manager/environment injection for provider and mail credentials.
- Object/database backups, monitoring, rate limiting, HTTPS, and documented recovery.

## Scoring principles

Show individual criteria and data freshness. Unknown values are not positive matches. Pet policies must be confirmed for the actual number, size, and breed of animals. Safety indicators must identify source, date range, geography, and denominator; do not infer that an area is safe or unsafe from incomplete incident counts.
