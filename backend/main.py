"""The Phantom backend."""

from fastapi import FastAPI

app = FastAPI(title="Phantom")


@app.get("/api/health", operation_id="health")
def health() -> dict[str, str]:
    """Check that the backend is running."""
    return {"status": "ok"}
