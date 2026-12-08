from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from services.images import generate_study_image

router = Router(name="images")


@router.message(Command("image"))
@router.message(F.text.lower().startswith("нарисуй"))
async def create_image(message: Message):
    prompt = message.text.replace("/image", "").replace("нарисуй", "").strip()
    if not prompt:
        await message.answer(
            "Напиши, что нужно нарисовать.\n"
            "Примеры:\n"
            "• /image клетка растения без подписей\n"
            "• нарисуй прямоугольный треугольник\n"
            "• нарисуй контурную карту Европы"
        )
        return

    wait = await message.answer("🖼 Генерирую учебное изображение...")
    url = await generate_study_image(prompt)

    if url:
        await message.answer_photo(photo=url, caption=f"Учебное изображение: {prompt}")
        await wait.delete()
    else:
        await wait.edit_text("Не удалось сгенерировать изображение. Попробуй другую формулировку.")
