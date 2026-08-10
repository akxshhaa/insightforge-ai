from fastapi import FastAPI

app = FastAPI(
    title="InsightForge AI",
    version="1.0.0",
    description="Enterprise Intelligence Platform powered by Agentic AI",
)


@app.get("/")
async def root():
    return {
        "application": "InsightForge AI",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
    }