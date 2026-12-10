from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from bot.keyboards.main_menu import get_main_menu

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    user_name = message.from_user.first_name or "друг"
    
    text = (
        f"Привет, {user_name}! 👋\n\n"
        "Я — <b>LifeMate AI</b> — твой персональный помощник, "
        "органайзер, репетитор и друг.\n\n"
        "Я помогу с расписанием, домашкой, подготовкой к контрольным, "
        "тренировками, сном и просто поболтать.\n\n"
        "Выбери раздел в меню ниже или просто напиши мне."
    )
    await message.answer(text, reply_markup=get_main_menu(), parse_mode="HTML")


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
