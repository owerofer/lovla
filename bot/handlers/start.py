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


@router.message(F.text == "📅 Расписание")
async def menu_schedule(message: Message) -> None:
    await message.answer(
        "📅 Раздел «Расписание» будет доступен на следующем этапе.\n"
        "Пока я запоминаю твоё школьное расписание и тренировки."
    )


@router.message(F.text == "📝 Домашние задания")
async def menu_homework(message: Message) -> None:
    await message.answer(
        "📝 Раздел «Домашние задания» появится позже.\n"
        "Ты сможешь присылать фото/скриншоты заданий — я их распознаю и помогу решить."
    )


@router.message(F.text == "🧠 Подготовка к контрольным")
async def menu_tests(message: Message) -> None:
    await message.answer(
        "🧠 Раздел «Подготовка к контрольным» в разработке.\n"
        "Скоро сможем составлять план подготовки и делать пробные работы."
    )


@router.message(F.text == "🏉 Тренировки")
async def menu_trainings(message: Message) -> None:
    await message.answer(
        "🏉 Раздел «Тренировки» будет готов на следующем этапе.\n"
        "Я уже знаю твоё расписание регби и зала."
    )


@router.message(F.text == "⏰ Сон и будильники")
async def menu_sleep(message: Message) -> None:
    await message.answer(
        "⏰ Раздел «Сон и будильники» появится позже.\n"
        "Буду напоминать вовремя лечь и поставить будильник."
    )


@router.message(F.text == "🎯 Мои цели")
async def menu_goals(message: Message) -> None:
    await message.answer(
        "🎯 Раздел «Мои цели» в разработке.\n"
        "Скоро сможем ставить цели по учёбе, спорту и привычкам."
    )


@router.message(F.text == "📊 Мой прогресс")
async def menu_progress(message: Message) -> None:
    await message.answer(
        "📊 Раздел «Мой прогресс» появится позже.\n"
        "Буду сохранять твои успехи, ошибки и результаты."
    )


@router.message(F.text == "🤖 Общение с AI")
async def menu_chat(message: Message) -> None:
    await message.answer(
        "🤖 Просто пиши мне обычным текстом — я отвечу.\n"
        "Полноценный режим «друга и наставника» подключим на следующих этапах."
    )


@router.message(F.text == "⚙️ Настройки")
async def menu_settings(message: Message) -> None:
    await message.answer(
        "⚙️ Раздел «Настройки» пока в разработке.\n"
        "Позже здесь можно будет менять время подъёма, уведомления и т.д."
    )


@router.message(F.text)
async def any_text(message: Message) -> None:
    await message.answer(
        "Понял тебя. Полноценное общение и AI-ответы появятся на следующих этапах.\n"
        "Пока можешь пользоваться меню ниже 👇",
        reply_markup=get_main_menu(),
    )
