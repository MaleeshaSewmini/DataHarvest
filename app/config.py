from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "DataHarvest"
    DEBUG: bool = True
    DATABASE_URL: str = "sqlite:///./dataharvest.db"
    REQUEST_TIMEOUT: int = 15

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()
