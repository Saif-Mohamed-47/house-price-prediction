from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "House Price Prediction API"
    DEBUG: bool = False

    class Config:
        env_file = ".env"

settings = Settings()
