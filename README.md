# PULSE-SELFBOT

Initial Python runtime scaffold for testing deployment on EthioDeploy.

## Start command

```bash
python bot.py
```

## Current status

- Basic Python worker startup and graceful shutdown.
- Configuration is read from environment variables.
- Telegram account connection and management features are not configured yet.

## Security

- Never commit Telegram login codes, passwords, session files, API keys, or session strings.
- Keep any future secrets in the hosting provider's encrypted environment variables.
- Do not share account credentials in chat.
