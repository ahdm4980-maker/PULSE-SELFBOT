import asyncio
import logging
from app.core.engine import PulseEngine
from app.core.logging import configure_logging
from app.core.settings import settings

async def main() -> None:
    configure_logging(settings.log_level)
    engine = PulseEngine()
    await engine.start()
    logging.getLogger(__name__).info('PULSE Soroush scaffold started; transport is disabled.')
    await engine.stop()

if __name__ == '__main__':
    asyncio.run(main())
