from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from services.mentor import chat_with_mentor

router = Router(name="chat")

# Простая память в оперативке (для одного пользователя достаточно)
user_history: dict[int, list] = {}


@router.message(F.text == "🤖 Общение с AI")
async def chat_menu(message: Message):
    await message.answer(
        "Просто пиши мне что угодно — я отвечу как друг и наставник.\n"
        "Можешь жаловаться, спрашивать совета, шутить или просто болтать."
    )


@router.message(F.text & ~F.text.startswith("/"))
async def ai_chat(message: Message):
    """Основной обработчик обычных сообщений — режим наставника."""
    user_id = message.from_user.id
    history = user_history.get(user_id, [])

    reply = await chat_with_mentor(message.text, history)

    # Обновляем историю
    history.append({"role": "user", "content": message.text})
    history.append({"role": "assistant", "content": reply})
    user_history[user_id] = history[-12:]  # храним последние 12 сообщений

    await message.answer(reply)
