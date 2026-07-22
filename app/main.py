from fastapi import FastAPI

app = FastAPI(
    title="AI Chat API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Chat API!"
    }

@app.get("/health")
def health():
    return {
        "status": "OK"
    }