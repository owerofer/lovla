from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_menu() -> ReplyKeyboardMarkup:
    keyboard = [
        [
            KeyboardButton(text="📅 Расписание"),
            KeyboardButton(text="📝 Домашние задания"),
        ],
        [
            KeyboardButton(text="🧠 Подготовка к контрольным"),
            KeyboardButton(text="🏉 Тренировки"),
        ],
        [
            KeyboardButton(text="⏰ Сон и будильники"),
            KeyboardButton(text="🎯 Мои цели"),
        ],
        [
            KeyboardButton(text="📊 Мой прогресс"),
            KeyboardButton(text="🤖 Общение с AI"),
        ],
        [
            KeyboardButton(text="⚙️ Настройки"),
        ],
    ]
    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        input_field_placeholder="Выбери раздел или просто напиши мне...",
    )
