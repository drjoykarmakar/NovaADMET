from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="ADMET_", env_file=".env", extra="ignore")
    env: str = "local"
    log_level: str = "INFO"
    api_key: str = "change-me"
    database_url: str = "sqlite:///./admet.db"
    model_dir: str = "artifacts/models"


settings = Settings()
