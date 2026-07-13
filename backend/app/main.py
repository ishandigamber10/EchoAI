from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router
from app.api.clone import router as clone_router

app = FastAPI(
    title="EchoAI API",
    version="1.0.0",
    description="AI Voice Cloning Backend powered by Chatterbox"
)

# Allow Frontend
origins = [
    "http://localhost:8080",
    "http://127.0.0.1:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(health_router)
app.include_router(clone_router)


@app.get("/")
def root():
    return {
        "message": "EchoAI Backend Running 🚀",
        "status": "online"
    }