import logging
from datetime import time

from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from zoneinfo import ZoneInfo

from config import settings
from database import async_session, User
from services.schedule import ScheduleService
from sqlalchemy import select

logger = logging.getLogger(__name__)
MOSCOW = ZoneInfo(settings.timezone)


async def get_all_users() -> list[User]:
    """Получаем всех пользователей для рассылки напоминаний."""
    async with async_session() as session:
        result = await session.execute(select(User))
        return list(result.scalars().all())


async def send_to_all(bot: Bot, text: str) -> None:
    """Отправляет сообщение всем пользователям."""
    users = await get_all_users()
    for user in users:
        try:
            await bot.send_message(chat_id=user.telegram_id, text=text, parse_mode="HTML")
        except Exception as e:
            logger.warning(f"Не удалось отправить сообщение пользователю {user.telegram_id}: {e}")


async def morning_school_reminder(bot: Bot) -> None:
    """Напоминание о начале учебного дня (отправляется в 08:00)."""
    weekday = ScheduleService.get_weekday()
    if weekday == 6:  # Воскресенье
        return

    lessons = ScheduleService.get_lessons_with_time(weekday)
    if not lessons:
        return

    first_lesson = lessons[0]
    text = (
        f"🌅 <b>Доброе утро!</b>\n\n"
        f"Сегодня {ScheduleService.format_day_name(weekday)}.\n"
        f"Первый урок: <b>{first_lesson[1]}</b> в {first_lesson[2].strftime('%H:%M')}.\n\n"
        f"Удачного дня! 💪"
    )
    await send_to_all(bot, text)


async def training_reminder(bot: Bot) -> None:
    """Напоминание о тренировке (за 1 час до начала)."""
    weekday = ScheduleService.get_weekday()
    training = ScheduleService.get_training(weekday)

    if training is None:
        return

    t = training["time"].strftime("%H:%M")
    text = (
        f"🏉 <b>Напоминание о тренировке!</b>\n\n"
        f"Сегодня: <b>{training['type']}</b>\n"
        f"Время: {t}\n"
        f"Не забудь взять: {training['equipment']}"
    )
    await send_to_all(bot, text)


async def evening_sleep_reminder(bot: Bot) -> None:
    """Вечернее напоминание о сне и будильнике (в 21:30)."""
    tomorrow_weekday = (ScheduleService.get_weekday() + 1) % 7
    tomorrow_name = ScheduleService.format_day_name(tomorrow_weekday)

    # Обычное время подъёма
    wake_up = "06:45"

    text = (
        f"🌙 <b>Пора готовиться ко сну</b>\n\n"
        f"Завтра {tomorrow_name}.\n"
        f"Рекомендуемое время подъёма: <b>{wake_up}</b>\n\n"
        f"Не забудь:\n"
        f"• Поставить будильник в приложении «Часы»\n"
        f"• Подготовить форму / учебники на завтра\n"
        f"• Лечь спать вовремя\n\n"
        f"Спокойной ночи! 😴"
    )
    await send_to_all(bot, text)


def setup_scheduler(bot: Bot) -> AsyncIOScheduler:
    """Настраивает и запускает планировщик задач."""
    scheduler = AsyncIOScheduler(timezone=MOSCOW)

    # Утреннее напоминание о школе — каждый день в 08:00
    scheduler.add_job(
        morning_school_reminder,
        trigger=CronTrigger(hour=8, minute=0, timezone=MOSCOW),
        kwargs={"bot": bot},
        id="morning_school",
        replace_existing=True,
    )

    # Напоминание о тренировке:
    # Регби Пн/Вт/Чт в 16:30 (за час до 17:30)
    # Регби Сб в 15:00 (за час до 16:00)
    # Зал Ср/Пт в 15:10 (за час до 16:10)

    # Понедельник, вторник, четверг — 16:30
    scheduler.add_job(
        training_reminder,
        trigger=CronTrigger(day_of_week="mon,tue,thu", hour=16, minute=30, timezone=MOSCOW),
        kwargs={"bot": bot},
        id="training_rugby_weekdays",
        replace_existing=True,
    )

    # Суббота — 15:00
    scheduler.add_job(
        training_reminder,
        trigger=CronTrigger(day_of_week="sat", hour=15, minute=0, timezone=MOSCOW),
        kwargs={"bot": bot},
        id="training_rugby_saturday",
        replace_existing=True,
    )

    # Среда и пятница — 15:10
    scheduler.add_job(
        training_reminder,
        trigger=CronTrigger(day_of_week="wed,fri", hour=15, minute=10, timezone=MOSCOW),
        kwargs={"bot": bot},
        id="training_gym",
        replace_existing=True,
    )

    # Вечернее напоминание о сне — каждый день в 21:30
    scheduler.add_job(
        evening_sleep_reminder,
        trigger=CronTrigger(hour=21, minute=30, timezone=MOSCOW),
        kwargs={"bot": bot},
        id="evening_sleep",
        replace_existing=True,
    )

    scheduler.start()
    logger.info("Планировщик задач запущен (часовой пояс: Europe/Moscow)")
    return scheduler
