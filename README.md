# PULSE-SELFBOT

Multi-user service foundation for independently managed customer accounts.

## Web preview

The Persian account-connection page is served by a small FastAPI app.

    pip install -r requirements.txt
    uvicorn web.app:app --host 0.0.0.0 --port ${PORT:-8000}

- Main page: `/`
- Health check: `/healthz`
- The web page is currently a UI prototype only. It does not authenticate customers or connect Telegram accounts.

## Worker

    python bot.py

The worker remains a separate process from the web app. Do not replace its Abasthan start command with the web command unless creating a separate web service.

## Current implementation

- Python worker startup and graceful shutdown.
- Environment-based configuration.
- Initial multi-tenant database schema for users, subscriptions, and account-link metadata.
- User and subscription repository helpers.
- Persian account connection UI prototype and FastAPI web entrypoint.

## Important deployment note

The current database module uses SQLite as a development scaffold. Do not use the local SQLite file as the production database for paying customers unless the host provides a persistent volume and backups. Before enabling customer registration or accepting payments, move to a managed persistent database and configure backups.

## Account and session security

- Each customer must explicitly authorize their own Telegram account connection.
- Never share one customer's account session with another customer.
- Never collect Telegram login codes or two-step verification passwords in this website.
- Never commit Telegram login codes, passwords, session files, API keys, or session strings.
- Account connection and encrypted per-customer session storage are not implemented.
- Provide customers a way to revoke their own account connection.
- Keep secrets in encrypted hosting environment variables or a dedicated secret manager.

## Not implemented yet

- Customer registration and authentication.
- Owner/admin authorization.
- Payment provider integration and verified payment webhooks.
- Telegram account connection using an approved, secure authorization flow.
- Encrypted per-customer session storage.
- Customer dashboard and service features.
