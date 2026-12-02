"""Settings via pydantic-settings"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    app_name: str = "MovieList"
    env: str = "dev"
    api_v1_prefix: str = "api/vi"
    secret_key: str = "change-me-to-a-long-random-string-min-32-chars"
    access_token_expire_minutes: int = 60
    jwt_algorithm: str = "HS256"
    databse_url: str = "postgresql+asyncpg://movielist:movielist@localhost:5432/movielist"
    test_database_url: str = "postgresql+asyncpg://movielist:movielist@localhost:5432/movielist_test"

@lru_cache
def get_settings() -> Settings:
    return Settings()



