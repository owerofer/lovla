from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from services.exam import make_preparation_plan, generate_mock_test

router = Router(name="exam")


class ExamStates(StatesGroup):
    waiting_data = State()


@router.message(F.text == "🧠 Подготовка к контрольным")
@router.message(Command("prepare"))
async def prepare_start(message: Message, state: FSMContext):
    await message.answer(
        "Напиши в одном сообщении:\n"
        "<b>Предмет | Темы | Дата контрольной</b>\n\n"
        "Пример:\n"
        "<code>Алгебра | Квадратные уравнения, теорема Виета | пятница</code>",
        parse_mode="HTML"
    )
    await state.set_state(ExamStates.waiting_data)
    await state.update_data(mode="plan")


@router.message(Command("mocktest"))
async def mocktest_start(message: Message, state: FSMContext):
    await message.answer(
        "Напиши: <b>Предмет | Темы</b>\n\n"
        "Пример:\n<code>Химия | Строение атома, периодическая система</code>",
        parse_mode="HTML"
    )
    await state.set_state(ExamStates.waiting_data)
    await state.update_data(mode="mock")


@router.message(ExamStates.waiting_data)
async def process_exam(message: Message, state: FSMContext):
    data = await state.get_data()
    mode = data.get("mode")
    text = message.text

    try:
        parts = [p.strip() for p in text.split("|")]
        if mode == "plan":
            if len(parts) < 3:
                await message.answer("Нужно три части: Предмет | Темы | Дата")
                return
            subject, topics, date = parts[0], parts[1], parts[2]
            result = await make_preparation_plan(subject, topics, date)
        else:
            if len(parts) < 2:
                await message.answer("Нужно: Предмет | Темы")
                return
            subject, topics = parts[0], parts[1]
            result = await generate_mock_test(subject, topics)

        await message.answer(result)
    except Exception as e:
        await message.answer(f"Ошибка: {e}")
    finally:
        await state.clear()
