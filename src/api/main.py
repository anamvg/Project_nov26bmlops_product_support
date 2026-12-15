"""
Minimal FastAPI application for the Nexus AI Support Assistant.

Run with:
    uv run uvicorn src.api.main:app --reload

Environment variables (see .env.example):
    API_KEY      Shared secret for the X-API-Key header.
    LLM_MODEL    Model name for tracing ("none" = deterministic baseline).
"""

from __future__ import annotations

import logging
import os
import time
import uuid

from fastapi import FastAPI, Header, HTTPException
from src.api.schemas import (
    TicketRequest,
    TicketResponse,
    Trace,
)
from src.investigate_ticket import investigate_ticket

# -----------------------------------------------------------------------------
# Configuration
# -----------------------------------------------------------------------------

# Server-side secret (never sent to the client).
API_KEY = os.getenv("API_KEY", "dev-secret-key")

# Prompt version (for tracing). Update this when the prompt changes.
PROMPT_VERSION = "v0.1.0"

# Model name (for tracing). "none" means the deterministic baseline.
MODEL_NAME = os.getenv("LLM_MODEL", "none")

# Threshold with action (Phase 3 requirement).
# If the ticket description is shorter than this, we flag it for human review.
MIN_DESCRIPTION_LENGTH = 10

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("nexus-assistant")


app = FastAPI(
    title="Nexus AI Support Assistant",
    version="0.1.0",
    description=(
        "AI-assisted support system that investigates Nexus support tickets "
        "and returns evidence-based internal recommendations."
    ),
)


# -----------------------------------------------------------------------------
# Routes
# -----------------------------------------------------------------------------

@app.get("/")
def root() -> dict:
    return {
        "message": "Nexus AI Support Assistant API",
        "docs": "/docs",
        "health": "/health",
    }

@app.get("/health")
def health() -> dict:
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/investigate", response_model=TicketResponse)
def investigate(
    request: TicketRequest,
    x_api_key: str | None = Header(default=None, alias="X-API-Key"),
) -> TicketResponse:
    """
    Investigate a ticket and return a structured recommendation.

    Access control: the client must send a valid X-API-Key header.
    Fallback: if the ticket is not found, return 404.
    Trace: every request gets a request_id, latency and prompt version.
    Threshold: short descriptions are flagged for human review.
    """
    # --- Access boundary: simple API-key check (Phase 3) ---
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    request_id = str(uuid.uuid4())
    start = time.perf_counter()

    try:
        result = investigate_ticket(request.ticket_id)
    except ValueError as exc:
        # Fallback: ticket not found -> 404 with trace info
        latency_ms = int((time.perf_counter() - start) * 1000)
        logger.warning(
            "request_id=%s ticket_id=%s status=not_found latency_ms=%d",
            request_id,
            request.ticket_id,
            latency_ms,
        )
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    # --- Threshold with action (Phase 3) ---
    # If the description is too short, override "proceed" with a human-review flag.
    if (
        result["refusal"]["decision"] == "proceed"
        and len(result["ticket_summary"]["description"].strip())
        < MIN_DESCRIPTION_LENGTH
    ):
        result["refusal"] = {
            "decision": "flag_mismatch",
            "reason": (
                f"Ticket description is shorter than {MIN_DESCRIPTION_LENGTH} "
                f"characters. Please review manually."
            ),
        }

    latency_ms = int((time.perf_counter() - start) * 1000)

    trace = Trace(
        request_id=request_id,
        prompt_version=PROMPT_VERSION,
        model=MODEL_NAME,
        latency_ms=latency_ms,
    )

    logger.info(
        "request_id=%s ticket_id=%s decision=%s latency_ms=%d",
        request_id,
        request.ticket_id,
        result["refusal"]["decision"],
        latency_ms,
    )

    return TicketResponse(request_id=request_id, trace=trace, **result)
