from fastapi import FastAPI

app = FastAPI(
    title="DataPilot API",
    description="Safe natural-language database analytics API",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "service": "datapilot-api",
        "version": "0.1.0",
    }