from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from sqlalchemy import select

from database import async_session, Goal

router = Router(name="goals")


class GoalStates(StatesGroup):
    waiting_goal = State()


@router.message(F.text == "🎯 Мои цели")
@router.message(Command("goals"))
async def goals_menu(message: Message):
    async with async_session() as session:
        result = await session.execute(
            select(Goal)
            .where(Goal.user_id == message.from_user.id)
            .where(Goal.is_completed == False)
            .order_by(Goal.created_at.desc())
        )
        goals = result.scalars().all()

    if not goals:
        text = "🎯 У тебя пока нет активных целей.\n\nНапиши /addgoal чтобы добавить."
    else:
        text = "<b>🎯 Твои цели:</b>\n\n"
        for g in goals:
            text += f"• [{g.category}] {g.title}\n"
        text += "\n/addgoal — добавить новую цель"

    await message.answer(text, parse_mode="HTML")


@router.message(Command("addgoal"))
async def add_goal_start(message: Message, state: FSMContext):
    await message.answer(
        "Напиши цель в формате:\n"
        "<b>Категория | Название</b>\n\n"
        "Категории: учёба, спорт, дисциплина, привычки, личное\n\n"
        "Пример:\n<code>учёба | Подтянуть алгебру до 4</code>",
        parse_mode="HTML"
    )
    await state.set_state(GoalStates.waiting_goal)


@router.message(GoalStates.waiting_goal)
async def add_goal_finish(message: Message, state: FSMContext):
    try:
        category, title = [x.strip() for x in message.text.split("|", 1)]
        async with async_session() as session:
            goal = Goal(
                user_id=message.from_user.id,
                category=category.lower(),
                title=title,
            )
            session.add(goal)
            await session.commit()
        await message.answer(f"✅ Цель добавлена: <b>{title}</b>", parse_mode="HTML")
    except Exception:
        await message.answer("Неверный формат. Используй: Категория | Название")
    finally:
        await state.clear()
