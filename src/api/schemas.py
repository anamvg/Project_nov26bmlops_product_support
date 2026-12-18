from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TicketRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ticket_id: str = Field(min_length=1, max_length=20)


class Trace(BaseModel):
    model: str = "none"
    prompt_version: str = "v0.1.0"   # get real values when llm is integrated
    latency_ms: int = Field(ge=0)
    tokens: int = 0                  # get real values when llm is integrated
    cost: float = 0.0                # get real values when llm is integrated


class RequestInfo(BaseModel):
    ticket_id: str


class Ticket(BaseModel):
    ticket_id: str
    title: str
    description: str
    severity: str
    status: str
    category: str
    product_version: str


class Customer(BaseModel):
    client_id: str
    product_version: str
    sla_tier: str


class VersionCheck(BaseModel):
    mismatch_detected: bool
    ticket_version: str
    client_version: str


class KnownIssueMatch(BaseModel):
    issue_id: str
    title: str
    score: int


class KnownIssueInvestigation(BaseModel):
    status: Literal[
        "matches_found",
        "no_match",
        "version_mismatch",
        "specialist_review_required",
    ]
    reason: str | None = None
    matches: list[KnownIssueMatch] = Field(default_factory=list)
    diagnostic_matches: list[KnownIssueMatch] = Field(default_factory=list)


class TechnicalEvidence(BaseModel):
    source: str
    section: str
    content: str
    score: int
    matching_keywords: list[str] = Field(default_factory=list)


class HumanReview(BaseModel):
    required: bool
    reasons: list[str] = Field(default_factory=list)


class TicketResponse(BaseModel):
    request_id: UUID
    trace: Trace
    request: RequestInfo
    ticket: Ticket
    customer: Customer
    version_check: VersionCheck
    known_issue_investigation: KnownIssueInvestigation
    technical_evidence: list[TechnicalEvidence] = Field(default_factory=list)
    uncertainties: list[str] = Field(default_factory=list)
    next_steps: list[str] = Field(default_factory=list)
    human_review: HumanReview
