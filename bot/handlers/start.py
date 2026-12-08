from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from sqlalchemy import select

from bot.keyboards.main_menu import get_main_menu
from database import async_session, User

router = Router(name="start")


async def get_or_create_user(...):  # оставляем как было
    ...


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    ...  # оставляем как было


@router.message(Command("menu"))
async def cmd_menu(message: Message) -> None:
    await message.answer("Главное меню:", reply_markup=get_main_menu())


@router.message(F.text == "⚙️ Настройки")
async def menu_settings(message: Message) -> None:
    await message.answer(
        "⚙️ Настройки\n\n"
        "Пока можно менять время подъёма через /wake\n"
        "Остальные настройки появятся позже."
    )
