from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "DataPilot API"
    app_version: str = "0.1.0"
    environment: str = "development"

    database_url: str = ""

    max_query_retries: int = 3
    max_result_rows: int = 500
    query_timeout_seconds: int = 5

    model_name: str = "default"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings = Settings()