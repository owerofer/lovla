from openai import AsyncOpenAI
from config import settings

client = AsyncOpenAI(api_key=settings.openai_api_key)


async def generate_study_image(prompt: str) -> str | None:
    """
    Генерирует учебное изображение через DALL-E.
    Возвращает URL картинки.
    """
    full_prompt = (
        f"Educational illustration for school student, clean, clear, no text, "
        f"no answers, no labels with solutions. Style: simple textbook diagram. "
        f"Subject: {prompt}"
    )

    try:
        response = await client.images.generate(
            model="dall-e-3",
            prompt=full_prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )
        return response.data[0].url
    except Exception as e:
        print(f"Ошибка генерации изображения: {e}")
        return None
