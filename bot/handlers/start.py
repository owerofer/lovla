from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from sqlalchemy import select

from bot.keyboards.main_menu import get_main_menu
from database import async_session, User

router = Router(name="start")


async def get_or_create_user(telegram_id: int, username: str | None, first_name: str | None, last_name: str | None) -> User:
    """Получает пользователя из БД или создаёт нового."""
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one_or_none()

        if user is None:
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                last_name=last_name,
            )
            session.add(user)
            await session.commit()
            await session.refresh(user)
        else:
            # Обновляем данные, если они изменились
            user.username = username
            user.first_name = first_name
            user.last_name = last_name
            await session.commit()

        return user


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """Обработка команды /start + сохранение пользователя в БД."""
    user = message.from_user
    await get_or_create_user(
        telegram_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name,
    )

    user_name = user.first_name or "друг"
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
