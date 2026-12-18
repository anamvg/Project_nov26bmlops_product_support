import json
import logging
import os
import time
from pathlib import Path
from uuid import UUID, uuid4

from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException

from api.schemas import TicketRequest, TicketResponse, Trace
from data.load_data import load_all_datasets
from investigation.workflow import investigate_ticket

load_dotenv()

API_KEY = os.getenv("API_KEY")
TRACE_FILE = Path("traces.jsonl")

# Confidence threshold: if the highest known-issue match score is below this,
# we escalate to human review instead of presenting a weak match.
CONFIDENCE_THRESHOLD = 3    # adjust if nessessary

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("nexus-assistant")

app = FastAPI(
    title="Nexus AI Support Assistant",
    version="0.1.0",
    description="Human-reviewed investigation of Nexus Platform support tickets.",
)


def _validate_version(ticket_id: str) -> None:
    """Raise 400 if the ticket's product_version is unknown."""
    datasets = load_all_datasets()
    tickets = datasets["tickets"]
    versions = set(datasets["product_versions"]["version_name"])

    row = tickets[tickets["ticket_id"] == ticket_id]
    if row.empty:
        return  # will be caught by investigate_ticket as 404

    version = row.iloc[0]["product_version"]
    if version not in versions:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown product version: {version}",
        )


def _build_trace(request_id: UUID, latency_ms: int) -> Trace:
    return Trace(
        model="none",
        prompt_version="v0.1.0",
        latency_ms=latency_ms,
        tokens=0,
        cost=0.0,
    )


def _write_trace(request_id, trace: Trace) -> None:
    """Write one trace line to traces.jsonl."""
    record = {
        "request_id": str(request_id),
        **trace.model_dump(),
    }
    try:
        with TRACE_FILE.open("a", encoding="utf-8") as file:
            file.write(json.dumps(record) + "\n")
    except OSError:
        logger.exception("Could not write trace for request %s", request_id)


def _escalation_response(
        request_id: UUID, 
        latency_ms: int, 
        reason: str
) -> TicketResponse:
    """Structured escalation response when investigation fails."""
    trace = _build_trace(request_id, latency_ms)
    _write_trace(request_id, trace)
    return TicketResponse.model_validate(
        {
            "request_id": request_id,
            "trace": trace.model_dump(),    # model.dump() for model_validate
            "request": {"ticket_id": ""},
            "ticket": {
                "ticket_id": "",
                "title": "",
                "description": "",
                "severity": "",
                "status": "",
                "category": "",
                "product_version": "",
            },
            "customer": {
                "client_id": "",
                "product_version": "",
                "sla_tier": "",
            },
            "version_check": {
                "mismatch_detected": False,
                "ticket_version": "",
                "client_version": "",
            },
            "known_issue_investigation": {
                "status": "specialist_review_required",
                "reason": reason,
                "matches": [],
                "diagnostic_matches": [],
            },
            "technical_evidence": [],
            "uncertainties": [reason],
            "next_steps": ["Escalate to human review."],
            "human_review": {
                "required": True,
                "reasons": [reason],
            },
        }
    )


@app.get("/")
def root() -> dict:
    return {
        "message": "Nexus AI Support Assistant API",
        "docs": "/docs",
        "health": "/health",
    }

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

    # Input validation: unknown product version -> 400
    _validate_version(request.ticket_id)

    try:
        result = investigate_ticket(request.ticket_id)

    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    except Exception as exc:
        # Retrieval/LLM failure -> structured escalation, not a crash
        logger.exception("Investigation failed for request %s", request_id)
        latency_ms = int((time.perf_counter() - start_time) * 1000)
        return _escalation_response(
            request_id=request_id,
            latency_ms=latency_ms,
            reason=f"Investigation failed: {exc}",
        )

    # Threshold with action: weak match -> escalate to human review
    matches = result["known_issue_investigation"].get("matches", [])
    if matches:
        top_score = max(m["score"] for m in matches)
        if top_score < CONFIDENCE_THRESHOLD:
            result["known_issue_investigation"]["status"] = "specialist_review_required"
            result["known_issue_investigation"]["reason"] = (
                f"Highest match score {top_score} is below the confidence "
                f"threshold {CONFIDENCE_THRESHOLD}."
            )
            result["human_review"]["required"] = True
            result["human_review"]["reasons"].append(
                "Match confidence below threshold "
                f"({top_score} < {CONFIDENCE_THRESHOLD})."
            )

    latency_ms = int((time.perf_counter() - start_time) * 1000)
    trace = _build_trace(request_id, latency_ms)
    _write_trace(request_id, trace)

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
