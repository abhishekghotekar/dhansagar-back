from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    RAZORPAY_KEY_ID: str
    RAZORPAY_KEY_SECRET: str
    
    PROJECT_NAME: str = "Razorpay FastAPI Integration"
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()
