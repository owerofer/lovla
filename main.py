import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import settings
from bot.handlers import get_routers

# Пробуем импортировать базу, но не падаем если не получается
try:
    from database import init_db
    DB_AVAILABLE = True
except Exception as e:
    logging.warning(f"База данных недоступна: {e}")
    DB_AVAILABLE = False


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        stream=sys.stdout,
    )
    logger = logging.getLogger(__name__)

    # === ОТЛАДКА ТОКЕНА ===
    logger.info(f"BOT_TOKEN length: {len(settings.bot_token)}")
    logger.info(f"BOT_TOKEN starts with: {settings.bot_token[:12]}...")
    logger.info(f"BOT_TOKEN ends with: ...{settings.bot_token[-8:]}")
    # =====================

    if DB_AVAILABLE:
        try:
            logger.info("Инициализация базы данных...")
            await init_db()
            logger.info("База данных готова")
        except Exception as e:
            logger.error(f"Не удалось подключиться к базе: {e}")
            logger.warning("Бот запускается БЕЗ базы данных")
    else:
        logger.warning("Бот запускается БЕЗ базы данных")

    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    for router in get_routers():
        dp.include_router(router)

    # Планировщик тоже делаем опциональным
    try:
        from scheduler import setup_scheduler
        scheduler = setup_scheduler(bot)
        logger.info("Планировщик запущен")
    except Exception as e:
        logger.warning(f"Планировщик не запущен: {e}")
        scheduler = None

    logger.info("LifeMate AI запускается...")
    try:
        await dp.start_polling(bot)
    finally:
        if scheduler:
            scheduler.shutdown()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Бот остановлен")
