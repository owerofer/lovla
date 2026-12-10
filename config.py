from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator


class Settings(BaseSettings):
    bot_token: str
    database_url: str = ""
    openai_api_key: str = ""
    timezone: str = "Europe/Moscow"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @field_validator("bot_token")
    @classmethod
    def clean_token(cls, v: str) -> str:
        # Убираем все пробелы, кавычки и лишние символы
        if v is None:
            return v
        v = v.strip()                     # убираем пробелы по краям
        v = v.replace('"', '').replace("'", "")  # убираем кавычки
        v = v.replace("BOT_TOKEN=", "")   # убираем возможный префикс
        v = "".join(v.split())            # убираем ВСЕ пробелы внутри
        return v


settings = Settings()
