from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message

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
        "Я распознаю, решу и объясню пошагово."
    )
    await message.answer(text, parse_mode="HTML")


@router.message(F.photo)
async def handle_photo(message: Message, bot: Bot) -> None:
    wait_msg = await message.answer("🔍 Распознаю задание и решаю... Подожди немного.")

    try:
        image_b64 = await download_photo_as_base64(message, bot)
        if not image_b64:
            await wait_msg.edit_text("Не удалось скачать фото. Попробуй ещё раз.")
            return

        solution = await analyze_homework(image_base64=image_b64)
        await wait_msg.edit_text(solution, parse_mode="HTML")

    except Exception as e:
        await wait_msg.edit_text(f"Ошибка при обработке: {e}")
