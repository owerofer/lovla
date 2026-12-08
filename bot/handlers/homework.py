from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import select

from database import async_session, Homework
from services.homework import download_photo_as_base64, analyze_homework

router = Router(name="homework")


@router.message(F.text == "📝 Домашние задания")
@router.message(Command("homework"))
async def homework_menu(message: Message) -> None:
    text = (
        "📝 <b>Домашние задания</b>\n\n"
        "Просто отправь мне:\n"
        "• Фотографию задания\n"
        "• Несколько фото\n"
        "• Скриншот\n"
        "• Или текст задания\n\n"
        "Я распознаю, решу и объясню пошагово.\n\n"
        "Команды:\n"
        "/addhomework — добавить задание\n"
        "/done — отметить выполненным\n"
        "/today — задания на сегодня\n"
        "/overdue — просроченные"
    )
    await message.answer(text, parse_mode="HTML")


@router.message(F.photo)
async def handle_photo(message: Message, bot: Bot) -> None:
    """Обработка фото домашнего задания."""
    wait_msg = await message.answer("🔍 Распознаю задание, решаю... Подожди немного.")

    try:
        image_b64 = await download_photo_as_base64(message, bot)
        if not image_b64:
            await wait_msg.edit_text("Не удалось скачать фото. Попробуй ещё раз.")
            return

        solution = await analyze_homework(image_base64=image_b64)

        # Сохраняем в базу
        async with async_session() as session:
            hw = Homework(
                user_id=message.from_user.id,
                original_text="[фото]",
                solution=solution,
            )
            session.add(hw)
            await session.commit()

        await wait_msg.edit_text(solution, parse_mode="HTML")

    except Exception as e:
        await wait_msg.edit_text(f"Ошибка при обработке: {e}")


@router.message(Command("addhomework"))
async def add_homework_text(message: Message) -> None:
    await message.answer(
        "Отправь текст задания или фото. Я его распознаю и сохраню."
    )


@router.message(Command("today"))
async def today_homework(message: Message) -> None:
    async with async_session() as session:
        result = await session.execute(
            select(Homework)
            .where(Homework.user_id == message.from_user.id)
            .where(Homework.is_done == False)
            .order_by(Homework.created_at.desc())
            .limit(10)
        )
        homeworks = result.scalars().all()

    if not homeworks:
        await message.answer("На сегодня активных заданий нет ✅")
        return

    text = "<b>📝 Твои задания:</b>\n\n"
    for i, hw in enumerate(homeworks, 1):
        subj = hw.subject or "Без предмета"
        text += f"{i}. {subj} (ID: {hw.id})\n"

    await message.answer(text, parse_mode="HTML")


@router.message(Command("done"))
async def mark_done(message: Message) -> None:
    await message.answer(
        "Чтобы отметить задание выполненным, напиши:\n"
        "<code>/done ID</code>\n\n"
        "ID можно посмотреть командой /today",
        parse_mode="HTML"
    )
