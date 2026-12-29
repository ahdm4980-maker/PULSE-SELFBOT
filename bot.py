"""PULSE-SELFBOT: safe startup and runtime check scaffold."""
import asyncio
import logging
import signal

from config import APP_NAME, LOG_LEVEL

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(APP_NAME)

async def main():
    logger.info("%s starting in test mode.", APP_NAME)
    logger.info("Runtime check passed. Telegram account connection is not configured yet.")
    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, stop_event.set)
        except NotImplementedError:
            pass
    await stop_event.wait()
    logger.info("%s stopped cleanly.", APP_NAME)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
