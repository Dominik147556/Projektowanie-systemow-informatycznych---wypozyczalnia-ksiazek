
from fastapi import FastAPI

app = FastAPI(
    title="BookFlow",
    description="Internetowy system obslugi wypozyczen ksiazek",
    version="0.3.0"
)


@app.get("/")
def home():
    return {
        "application": "BookFlow",
        "version": "0.3.0",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "ok"}
