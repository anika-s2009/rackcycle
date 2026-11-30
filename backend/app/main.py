from fastapi import FastAPI

app = FastAPI(
    title="RackCycle API",
    description="Data-center waste heat and hardware lifecycle optimization API.",
    version="0.1.0"
)

@app.get("/health")
def health_check() -> dict[str,str]:
    return {
        "status": "ok",
        "service": "rackcycle-api"
    }