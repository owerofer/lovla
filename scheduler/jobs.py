import logging
from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from zoneinfo import ZoneInfo

logger = logging.getLogger(__name__)
MOSCOW = ZoneInfo("Europe/Moscow")


async def morning_reminder(bot: Bot, chat_id: int):
    text = (
        "🌅 <b>Доброе утро!</b>\n\n"
        "Не забудь проверить расписание и собрать рюкзак.\n"
        "Удачного дня! 💪"
    )
    try:
        await bot.send_message(chat_id, text, parse_mode="HTML")
    except Exception as e:
        logger.warning(f"Не удалось отправить утреннее напоминание: {e}")


async def evening_sleep_reminder(bot: Bot, chat_id: int):
    text = (
        "🌙 <b>Пора готовиться ко сну</b>\n\n"
        "Рекомендуемое время подъёма: <b>06:45</b>\n"
        "Лучше лечь спать до 22:30–23:00.\n\n"
        "Не забудь поставить будильник!"
    )
    try:
        await bot.send_message(chat_id, text, parse_mode="HTML")
    except Exception as e:
        logger.warning(f"Не удалось отправить вечернее напоминание: {e}")


def setup_scheduler(bot: Bot, admin_id: int = None) -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler(timezone=MOSCOW)

    if admin_id:
        # Утро — 7:30
        scheduler.add_job(
            morning_reminder,
            trigger=CronTrigger(hour=7, minute=30, timezone=MOSCOW),
            kwargs={"bot": bot, "chat_id": admin_id},
            id="morning",
            replace_existing=True,
        )

        # Вечер — 21:30
        scheduler.add_job(
            evening_sleep_reminder,
            trigger=CronTrigger(hour=21, minute=30, timezone=MOSCOW),
            kwargs={"bot": bot, "chat_id": admin_id},
            id="evening",
            replace_existing=True,
        )

    scheduler.start()
    logger.info("Планировщик запущен")
    return scheduler
