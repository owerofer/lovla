from openai import AsyncOpenAI
from config import settings

client = AsyncOpenAI(api_key=settings.openai_api_key)


async def make_preparation_plan(subject: str, topics: str, date: str) -> str:
    prompt = (
        f"Составь реалистичный план подготовки к контрольной.\n"
        f"Предмет: {subject}\n"
        f"Темы: {topics}\n"
        f"Дата контрольной: {date}\n\n"
        f"Учти, что у ученика есть школа и тренировки. "
        f"План должен быть по дням, с конкретными действиями."
    )
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1000,
    )
    return response.choices[0].message.content.strip()


async def generate_mock_test(subject: str, topics: str) -> str:
    prompt = (
        f"Составь пробную контрольную работу по предмету «{subject}».\n"
        f"Темы: {topics}\n"
        f"5–7 заданий разной сложности. Только условия, без ответов."
    )
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1200,
    )
    return response.choices[0].message.content.strip()
