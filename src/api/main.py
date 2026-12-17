import json
import logging
import os
import time
from pathlib import Path
from uuid import uuid4

from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException

from api.schemas import TicketRequest, TicketResponse
from investigation.workflow import investigate_ticket

load_dotenv()

API_KEY = os.getenv("API_KEY")
TRACE_FILE = Path("traces.jsonl")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("nexus-assistant")

app = FastAPI(
    title="Nexus AI Support Assistant",
    version="0.1.0",
    description="Human-reviewed investigation of Nexus Platform support tickets.",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/investigate", response_model=TicketResponse)
def investigate(
    request: TicketRequest,
    x_api_key: str | None = Header(default=None, alias="X-API-Key"),
):
    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="API key is not configured on the server.",
        )

    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key.",
        )

    request_id = uuid4()
    start_time = time.perf_counter()

    try:
        result = investigate_ticket(request.ticket_id)

    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    except Exception as exc:
        logger.exception("Investigation failed for request %s", request_id)
        raise HTTPException(
            status_code=500,
            detail="Investigation failed. Please escalate to human review.",
        ) from exc

    latency_ms = int((time.perf_counter() - start_time) * 1000)

    trace = {
        "request_id": str(request_id),
        "model": "none",
        "prompt_version": "not_applicable",
        "latency_ms": latency_ms,
        "tokens": None,
        "cost": None,
    }

    try:
        with TRACE_FILE.open("a", encoding="utf-8") as file:
            file.write(json.dumps(trace) + "\n")
    except OSError:
        logger.exception("Could not write trace for request %s", request_id)

    logger.info(
        "Investigation completed: request_id=%s ticket_id=%s latency_ms=%s",
        request_id,
        request.ticket_id,
        latency_ms,
    )

    return TicketResponse(
        request_id=request_id,
        trace=trace,
        **result,
    )
