from fastapi import FastAPI

app = FastAPI(
    title="QUANTAMIR API",
    description="Core API for the QUANTAMIR FinTech Platform",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "project": "QUANTAMIR",
        "message": "QUANTAMIR API is running",
        "status": "online",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
    }