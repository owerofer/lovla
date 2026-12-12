from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Временно прописываем прямо здесь
    bot_token: str = "9059146860:AAHd9ssdi67GUKBxxhgnSzTrQ1Btw1Xj5KM"
    openai_api_key: str = "ВСТАВЬ_СЮДА_СВОЙ_OPENAI_КЛЮЧ"   # ← замени на свой sk-...
    database_url: str = ""
    timezone: str = "Europe/Moscow"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
