# PULSE-SELFBOT

Multi-user service foundation for independently managed customer accounts.

## Runtime

    pip install -r requirements.txt
    python bot.py

## Current implementation

- Python worker startup and graceful shutdown.
- Environment-based configuration.
- Initial multi-tenant database schema for users, subscriptions, and account-link metadata.
- User and subscription repository helpers in `modules/users.py` and `modules/subscriptions.py`.

## Important deployment note

The current database module uses SQLite as a development scaffold. Do not use the local SQLite file as the production database for paying customers unless the host provides a persistent volume and backups. Before enabling customer registration or accepting payments, move to a managed persistent database and configure backups.

## Account and session security

- Each customer must explicitly authorize their own Telegram account connection.
- Never share one customer's account session with another customer.
- Never commit Telegram login codes, passwords, session files, API keys, or session strings.
- Do not send customer credentials or session strings through chat.
- Session storage and account connection flows are not implemented yet.
- Provide customers a way to revoke their own account connection.
- Keep secrets in encrypted hosting environment variables or a dedicated secret manager.

## Not implemented yet

- Customer-facing registration and authentication.
- Owner/admin authorization.
- Payment provider integration and verified payment webhooks.
- Telegram account connection and encrypted per-customer session storage.
- Customer dashboard and service features.
