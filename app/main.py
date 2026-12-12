from fastapi import FastAPI

from app.settings import Settings

settings = Settings()

app = FastAPI(title=settings.app_name)


@app.get("/health")
def health_check():
    return {"status": "healthy"}
