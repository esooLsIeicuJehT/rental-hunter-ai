# Deployment checklist

This repository is not yet deployed. Before production:

1. Choose the hosting target (Lightsail container/instance or another managed runtime).
2. Provision HTTPS, domain, firewall rules, and backups.
3. Provision PostgreSQL and apply migrations.
4. Configure rental-provider and email credentials through a server-side secret store.
5. Implement and test the provider adapter, scheduled jobs, and alert delivery.
6. Add authentication, authorization, rate limits, and audit logging.
7. Replace demo data and label source timestamps.
8. Test mobile layouts, backup restore, alert unsubscribe, and failure handling.

Never expose database URLs, API keys, SMTP passwords, or private household settings in the frontend or Git history.
