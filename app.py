from fastapi import FastAPI

app = FastAPI(title="lumen-console-147", description="AI/ML developer tools - from vibe coding to agentic engineering")

@app.get("/health", tags=["health"])
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "service": "lumen-console-147"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
