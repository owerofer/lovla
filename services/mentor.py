from openai import AsyncOpenAI
from config import settings

client = AsyncOpenAI(api_key=settings.openai_api_key)


SYSTEM_PROMPT = """
Ты — LifeMate AI, дружелюбный и умный помощник подростка.
Ты совмещаешь роли: друг, наставник и лёгкий мотиватор.

Стиль общения:
- Естественный, без официоза
- Можно шутить и слегка подкалывать, но без унижения
- Честно говори, что ты ИИ
- Не читай длинные мотивационные лекции
- Если человек расстроен — сначала выслушай и поддержи, потом предлагай решения
- Не изображай психолога и не заменяй реальных друзей
- Помогай становиться самостоятельнее

Ты знаешь расписание школы и тренировок пользователя.
Отвечай коротко и по делу, на русском языке.
"""


async def chat_with_mentor(user_message: str, history: list[dict] | None = None) -> str:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    if history:
        messages.extend(history[-8:])  # последние 8 сообщений для контекста

    messages.append({"role": "user", "content": user_message})

    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        max_tokens=700,
        temperature=0.8,
    )
    return response.choices[0].message.content.strip()
