"""
Pydantic schemas for the Nexus AI Support Assistant API.

These schemas define the request and response structure and provide
automatic validation (see Output Contract in docs/output_contract.md).

The candidate issues in the response come from the deterministic
keyword baseline (src/data/keyword_baseline.py).
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class TicketRequest(BaseModel):
    """Request body for the /investigate endpoint."""

    ticket_id: str = Field(
        ...,
        description="Ticket ID, e.g. TK-001",
        examples=["TK-001"],
        min_length=1,
        max_length=20,
    )


class TicketSummary(BaseModel):
    ticket_id: str
    title: str
    description: str
    severity: str
    product_version: str


class CustomerContext(BaseModel):
    client_id: str
    company_name: str | None
    registered_version: str | None
    sla_tier: str | None
    version_mismatch: bool


class CandidateIssue(BaseModel):
    issue_id: str
    title: str
    component: str
    symptoms: str
    affected_versions: str
    workaround: str
    fixed_in_version: str
    severity: str
    match_status: str


class Refusal(BaseModel):
    decision: Literal["proceed", "flag_mismatch", "no_match", "escalate"]
    reason: str


class Trace(BaseModel):
    """
    Per-request trace information.

    model="none" means the deterministic baseline is used (no LLM).
    """

    request_id: str
    prompt_version: str
    model: str
    latency_ms: int


class TicketResponse(BaseModel):
    """Structured response returned by the API."""

    request_id: str
    trace: Trace
    ticket_summary: TicketSummary
    customer_context: CustomerContext
    candidate_issues: list[CandidateIssue]
    refusal: Refusal
    