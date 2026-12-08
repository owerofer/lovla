from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from services.schedule import ScheduleService

router = Router(name="schedule")


@router.message(F.text == "📅 Расписание")
@router.message(Command("schedule"))
async def show_schedule(message: Message) -> None:
    text = ScheduleService.get_today_and_tomorrow_schedule()
    next_lesson = ScheduleService.get_next_lesson()
    if next_lesson:
        text += f"\n\n{'─' * 20}\n\n{next_lesson}"
    await message.answer(text, parse_mode="HTML")


@router.message(F.text == "🏉 Тренировки")
@router.message(Command("trainings"))
async def show_trainings(message: Message) -> None:
    today_text = ScheduleService.format_training()
    full = ScheduleService.get_full_trainings()
    text = f"{today_text}\n\n{'─' * 20}\n\n{full}"
    await message.answer(text, parse_mode="HTML")
