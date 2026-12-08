from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

from config import settings

MOSCOW = ZoneInfo(settings.timezone)

# Время уроков
LESSON_TIMES = [
    (1, time(9, 0), time(9, 45)),
    (2, time(9, 55), time(10, 40)),
    (3, time(11, 0), time(11, 45)),
    (4, time(12, 5), time(12, 50)),
    (5, time(13, 5), time(13, 50)),
    (6, time(14, 0), time(14, 45)),
    (7, time(14, 50), time(15, 35)),
]

# Школьное расписание (0 = понедельник ... 6 = воскресенье)
SCHOOL_SCHEDULE = {
    0: [  # Понедельник
        "Разговоры о важном",
        "Геометрия",
        "Английский",
        "Вероятность и статистика",
        "Химия",
        "Алгебра",
        "Физкультура",
    ],
    1: [  # Вторник
        "История",
        "Английский",
        "Биология",
        "География",
        "ОБЗР",
        "Русский",
    ],
    2: [  # Среда
        "Технология",
        "Английский",
        "История",
        "Информатика",
        "Физика",
        "Принципы и основные разделы орфографии и пунктуации",
    ],
    3: [  # Четверг
        "Геометрия",
        "География",
        "Алгебра",
        "Английский",
        "Россия — моя гордость",
    ],
    4: [  # Пятница
        "Химия",
        "Физкультура",
        "Биология",
        "Английский",
        "Литература",
        "Английский",
    ],
    5: [  # Суббота
        "Физика",
        "Литература",
        "Алгебра",
        "Русский",
        "Музыка",
    ],
    6: [],  # Воскресенье — выходной
}

# Тренировки
TRAININGS = {
    0: {"type": "Регби", "time": time(17, 30), "equipment": "форма и бутсы"},       # Пн
    1: {"type": "Регби", "time": time(17, 30), "equipment": "форма и бутсы"},       # Вт
    2: {"type": "Тренажёрный зал", "time": time(16, 10), "equipment": "спортивная форма и кроссовки"},  # Ср
    3: {"type": "Регби", "time": time(17, 30), "equipment": "форма и бутсы"},       # Чт
    4: {"type": "Тренажёрный зал", "time": time(16, 10), "equipment": "спортивная форма и кроссовки"},  # Пт
    5: {"type": "Регби", "time": time(16, 0), "equipment": "форма и бутсы"},        # Сб
    6: None,  # Вс
}


class ScheduleService:
    @staticmethod
    def now() -> datetime:
        return datetime.now(MOSCOW)

    @staticmethod
    def get_weekday(dt: datetime | None = None) -> int:
        if dt is None:
            dt = ScheduleService.now()
        return dt.weekday()  # 0 = пн ... 6 = вс

    @staticmethod
    def format_day_name(weekday: int) -> str:
        names = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
        return names[weekday]

    @classmethod
    def get_school_day(cls, weekday: int | None = None) -> list[str]:
        if weekday is None:
            weekday = cls.get_weekday()
        return SCHOOL_SCHEDULE.get(weekday, [])

    @classmethod
    def get_lessons_with_time(cls, weekday: int | None = None) -> list[tuple[int, str, time, time]]:
        """Возвращает список (номер, предмет, начало, конец)"""
        subjects = cls.get_school_day(weekday)
        result = []
        for i, subject in enumerate(subjects):
            if i < len(LESSON_TIMES):
                num, start, end = LESSON_TIMES[i]
                result.append((num, subject, start, end))
        return result

    @classmethod
    def format_school_schedule(cls, weekday: int | None = None) -> str:
        if weekday is None:
            weekday = cls.get_weekday()

        day_name = cls.format_day_name(weekday)
        lessons = cls.get_lessons_with_time(weekday)

        if not lessons:
            return f"<b>{day_name}</b>\n\nВыходной 🏖"

        lines = [f"<b>{day_name}</b>\n"]
        for num, subject, start, end in lessons:
            lines.append(f"{num}. {start.strftime('%H:%M')}–{end.strftime('%H:%M')} — {subject}")

        return "\n".join(lines)

    @classmethod
    def get_next_lesson(cls) -> str | None:
        now = cls.now()
        weekday = now.weekday()
        lessons = cls.get_lessons_with_time(weekday)

        if not lessons:
            return None

        current_time = now.time()

        for num, subject, start, end in lessons:
            if current_time < start:
                return f"Следующий урок: <b>{subject}</b>\nНачало в {start.strftime('%H:%M')}"
            if start <= current_time <= end:
                return f"Сейчас идёт: <b>{subject}</b>\nДо конца: {end.strftime('%H:%M')}"

        return "Уроки на сегодня закончились ✅"

    @classmethod
    def get_training(cls, weekday: int | None = None) -> dict | None:
        if weekday is None:
            weekday = cls.get_weekday()
        return TRAININGS.get(weekday)

    @classmethod
    def format_training(cls, weekday: int | None = None) -> str:
        if weekday is None:
            weekday = cls.get_weekday()

        day_name = cls.format_day_name(weekday)
        training = cls.get_training(weekday)

        if training is None:
            return f"<b>{day_name}</b>\n\nТренировок нет 💤"

        t = training["time"].strftime("%H:%M")
        return (
            f"<b>{day_name}</b>\n\n"
            f"🏉 <b>{training['type']}</b>\n"
            f"⏰ Время: {t}\n"
            f"🎒 Взять: {training['equipment']}"
        )

    @classmethod
    def get_today_and_tomorrow_schedule(cls) -> str:
        today = cls.get_weekday()
        tomorrow = (today + 1) % 7

        text = (
            "<b>📅 Расписание</b>\n\n"
            f"{cls.format_school_schedule(today)}\n\n"
            f"{'─' * 20}\n\n"
            f"{cls.format_school_schedule(tomorrow)}"
        )
        return text

    @classmethod
    def get_full_trainings(cls) -> str:
        lines = ["<b>🏉 Тренировки на неделю</b>\n"]
        for day in range(7):
            training = cls.get_training(day)
            day_name = cls.format_day_name(day)
            if training:
                t = training["time"].strftime("%H:%M")
                lines.append(f"• {day_name}: {training['type']} в {t}")
            else:
                lines.append(f"• {day_name}: —")
        return "\n".join(lines)
