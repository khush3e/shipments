from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Logistics API"
    DATABASE_URL: str = "postgresql://khushpatel@localhost:5433/shipments_db"

    # This tells Pydantic to ignore any extra variables in your .env file
    # that are not explicitly defined in this class (like APP_ENV).
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()