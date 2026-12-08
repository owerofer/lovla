from datetime import time
from zoneinfo import ZoneInfo
from config import settings

MOSCOW = ZoneInfo(settings.timezone)


def recommend_sleep_time(wake_up: time = time(6, 45)) -> str:
    """Рекомендует время отхода ко сну (примерно 8–9 часов сна)."""
    # Простая рекомендация: ложиться за 8.5–9 часов до подъёма
    hour = wake_up.hour - 9
    if hour < 0:
        hour += 24
    return f"{hour:02d}:30 – {hour:02d}:45"


def format_sleep_message(wake_up: time = time(6, 45)) -> str:
    sleep_rec = recommend_sleep_time(wake_up)
    return (
        f"🌙 <b>Режим сна</b>\n\n"
        f"Рекомендуемое время подъёма: <b>{wake_up.strftime('%H:%M')}</b>\n"
        f"Лучше лечь спать примерно в: <b>{sleep_rec}</b>\n\n"
        f"Не забудь поставить будильник в приложении «Часы» на iPhone."
    )
