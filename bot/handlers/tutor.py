from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from services.tutor import generate_question, check_answer, generate_similar_task

router = Router(name="tutor")


class TutorStates(StatesGroup):
    waiting_answer = State()


@router.message(Command("check"))
@router.message(F.text.lower().contains("проверь меня"))
async def start_check(message: Message, state: FSMContext):
    await message.answer(
        "Напиши тему, по которой хочешь проверить знания (например: «квадратные уравнения» или «клетка»):"
    )
    await state.set_state(TutorStates.waiting_answer)
    await state.update_data(step="topic")


@router.message(TutorStates.waiting_answer)
async def process_tutor(message: Message, state: FSMContext):
    data = await state.get_data()
    step = data.get("step")

    if step == "topic":
        topic = message.text
        question = await generate_question(topic)
        await state.update_data(topic=topic, question=question, step="answer")
        await message.answer(f"Вопрос:\n\n<b>{question}</b>\n\nНапиши свой ответ:", parse_mode="HTML")

    elif step == "answer":
        topic = data["topic"]
        question = data["question"]
        user_answer = message.text

        result = await check_answer(question, user_answer, topic)
        similar = await generate_similar_task(topic)

        text = (
            f"{result}\n\n"
            f"{'─'*20}\n\n"
            f"<b>Похожее задание для закрепления:</b>\n{similar}"
        )
        await message.answer(text, parse_mode="HTML")
        await state.clear()
