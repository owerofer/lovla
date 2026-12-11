
async def analyze_homework(image_base64: str | None = None, text: str | None = None) -> str:
    logger.info(f"OpenAI key loaded: {bool(settings.openai_api_key)}")
    logger.info(f"Key starts with: {settings.openai_api_key[:8] if settings.openai_api_key else 'None'}...")

    if client is None:
        return "OpenAI API ключ не настроен. Добавь OPENAI_API_KEY в переменные Railway."

    content = []

    system_prompt = (
        "Ты — опытный школьный репетитор. "
        "Пользователь присылает домашнее задание (фото или текст). "
        "Твоя задача:\n"
        "1. Распознать предмет и тему\n"
        "2. Найти все задания\n"
        "3. Решить каждое задание пошагово\n"
        "4. Дать итоговый ответ\n"
        "5. Объяснять понятно, как школьнику\n\n"
        "Если фото нечёткое — скажи об этом. "
        "Не выдумывай условия. Отвечай на русском."
    )

    if image_base64:
        content.append({
            "type": "image_url",
            "image_url": {"url": f"data:image/jpeg;base64,{image_base64}"}
        })

    if text:
        content.append({"type": "text", "text": text})
    else:
        content.append({"type": "text", "text": "Реши домашнее задание на фото."})

    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": content},
            ],
            max_tokens=2000,
        )
        return response.choices[0].message.content
    except Exception as e:
        logger.error(f"Ошибка OpenAI: {e}")
        return f"Произошла ошибка при обработке задания: {e}"
