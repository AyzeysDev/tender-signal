"""FastAPI entrypoint for the AI analysis service.

Status: scaffold only. The single route below is a liveness probe.
Extraction/embedding/retrieval endpoints are added with the Phase 0
implementation ticket, once there is a real document pipeline and a
documented model-provider abstraction (see README.md).
"""

from datetime import UTC, datetime

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="TenderSignal AI Analysis Service")


class HealthResponse(BaseModel):
    service: str
    status: str
    checked_at_utc: datetime


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        service="ai-analysis-python", status="ok", checked_at_utc=datetime.now(UTC)
    )
