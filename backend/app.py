from fastapi import FastAPI

app = FastAPI(title="Voice Cloning API")

@app.get("/")
def root():
    return {
        "status": "running",
        "gpu": "checking..."
    }