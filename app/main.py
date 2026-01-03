from fastapi import FastAPI
from app.routes.assistant import router as assistant_router

app = FastAPI(
    title="AI Voice First Aid Assistant",
    description="Microsoft Imagine Cup Health Assistant",
    version="1.0"
)

app.include_router(assistant_router)

@app.get("/")
def home():
    return {"message": "AI First Aid Assistant is running"}
