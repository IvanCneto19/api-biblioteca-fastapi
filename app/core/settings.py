from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DB_FILE: str = "biblioteca.db"

    class Config:
        env_file = ".env"


settings = Settings()