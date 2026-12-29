"""Environment-based configuration. Never put credentials in source code."""
import os

APP_NAME = "PULSE-SELFBOT"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
RUN_MODE = os.getenv("RUN_MODE", "test").lower()
