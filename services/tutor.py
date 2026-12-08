from openai import AsyncOpenAI
from config import settings

client = AsyncOpenAI(api_key=settings.openai_api_key)


async def generate_question(topic: str, subject: str = "") -> str:
    prompt = (
        f"Ты — школьный репетитор. Составь один понятный вопрос для проверки знаний "
        f"по теме «{topic}» (предмет: {subject or 'общий'}).\n"
        f"Вопрос должен быть без ответа. Только сам вопрос."
    )
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300,
    )
    return response.choices[0].message.content.strip()


async def check_answer(question: str, user_answer: str, topic: str) -> str:
    prompt = (
        f"Вопрос: {question}\n"
        f"Ответ ученика: {user_answer}\n"
        f"Тема: {topic}\n\n"
        f"Проверь ответ. Если неправильно — объясни ошибку и дай правильный ответ. "
        f"Если правильно — похвали и кратко закрепи. Отвечай на русском."
    )
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=600,
    )
    return response.choices[0].message.content.strip()


async def generate_similar_task(topic: str) -> str:
    prompt = (
        f"Придумай одно похожее задание по теме «{topic}» для закрепления. "
        f"Только условие задания, без решения."
    )
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=400,
    )
    return response.choices[0].message.content.strip()
