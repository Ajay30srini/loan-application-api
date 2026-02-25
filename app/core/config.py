from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Loan Application API"
    DATABASE_URL: str = "sqlite:///./loan_app.db"
    CORS_ORIGINS: str = "*"

settings = Settings()