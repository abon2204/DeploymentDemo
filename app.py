# main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "ok", "message": "FastAPI demo endpoint is live 🚀"}
