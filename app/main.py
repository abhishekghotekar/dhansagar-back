from fastapi import FastAPI
from app.api.v1.endpoints import payment
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(payment.router, prefix="/api/v1/payments", tags=["payments"])

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}"}
