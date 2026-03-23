from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str

    # Security
    SECRET_KEY: str = "supersecretkey"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALGORITHM: str = "HS256"

    # Debug
    DEBUG: bool = True
    FRONTEND_URL: str = "https://weddingchime.com"

    class Config:
        env_file = ".env"

settings = Settings()

# ✅ print AFTER creation
print(settings.DATABASE_URL)
print(settings.FRONTEND_URL)