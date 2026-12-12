from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    bot_token: str = "9059146860:AAHd9ssdi67GUKBxxhgnSzTrQ1Btw1Xj5KM"
    
    openai_api_key: str = "sk-proj-E8IJRezTJZj9MliOAwWNHvK_8sGSRZoGlyPgNtE-E0XgOL791LP6vl40i-bPm_jD7uq12CxckTT3BlbkFJE1pcUm8d6NTD1b23niHqeU5AXXozwMsZsgflZ_Qd-QYFfCi5nb2nYta2QGmG6gFJhAHZWRIIA"
    
    database_url: str = ""
    timezone: str = "Europe/Moscow"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
