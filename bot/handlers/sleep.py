from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from datetime import time

from services.sleep import format_sleep_message

router = Router(name="sleep")


@router.message(F.text == "⏰ Сон и будильники")
@router.message(Command("sleep"))
@router.message(Command("alarm"))
@router.message(Command("wake"))
async def sleep_handler(message: Message):
    # Пока используем стандартное время 06:45
    text = format_sleep_message(time(6, 45))
    text += (
        "\n\n"
        "Команды:\n"
        "/sleep — режим сна\n"
        "/alarm — напомнить про будильник\n"
        "/wake — текущее время подъёма"
    )
    await message.answer(text, parse_mode="HTML")
