from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "development"
    database_url: str = "postgresql://postgres:postgres@localhost:5432/shipmenets"

    class Config:
        env_file = ".env"


settings = Settings()
