from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import select, func

from database import async_session, Progress, Goal

router = Router(name="progress")


@router.message(F.text == "📊 Мой прогресс")
@router.message(Command("progress"))
async def show_progress(message: Message):
    async with async_session() as session:
        # Количество целей
        goals_count = await session.scalar(
            select(func.count()).select_from(Goal).where(
                Goal.user_id == message.from_user.id,
                Goal.is_completed == False
            )
        )

        # Последние записи прогресса
        result = await session.execute(
            select(Progress)
            .where(Progress.user_id == message.from_user.id)
            .order_by(Progress.created_at.desc())
            .limit(5)
        )
        records = result.scalars().all()

    text = (
        f"<b>📊 Твой прогресс</b>\n\n"
        f"Активных целей: <b>{goals_count or 0}</b>\n\n"
    )

    if records:
        text += "<b>Последние результаты:</b>\n"
        for r in records:
            text += f"• {r.subject or 'Общее'} — {r.result or '—'}\n"
    else:
        text += "Пока нет сохранённых результатов."

    await message.answer(text, parse_mode="HTML")
