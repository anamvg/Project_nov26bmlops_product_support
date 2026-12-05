"""
Minimal Vertical Slice for the Nexus AI Support Assistant.

Investigates a single ticket and returns a structured recommendation
according to the Output Contract (docs/output_contract.md).

Usage:
    uv run python src/investigate_ticket.py TK-001   # Nominal
    uv run python src/investigate_ticket.py TK-007   # Ambiguous
    uv run python src/investigate_ticket.py TK-014   # Invalid
"""

from __future__ import annotations

import sys
from pathlib import Path

# Allow running as a script from the project root.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.load_data import load_all_datasets
from src.data.validate_data import detect_version_mismatches


# -----------------------------------------------------------------------------
# Known-issue matching
# -----------------------------------------------------------------------------

def _version_in_affected(version: str, affected: str) -> bool:
    """Check whether a version appears in a pipe-separated affected list."""
    return version in [v.strip() for v in affected.split("|")]


def _symptom_overlap(description: str, symptoms: str) -> bool:
    """
    Very simple deterministic symptom check: does at least one significant
    token from the known-issue symptoms appear in the ticket description?
    """
    desc = description.lower()
    tokens = [
        t.strip(".,;:()'\"")
        for t in symptoms.lower().split()
        if len(t) > 4
    ]
    return any(token in desc for token in tokens)


def find_candidate_issues(
    ticket: dict,
    known_issues_df,
    max_candidates: int = 5,
) -> list[dict]:
    """Return known issues whose affected versions and symptoms match."""
    candidates = []
    for _, issue in known_issues_df.iterrows():
        version_match = _version_in_affected(
            ticket["product_version"], issue["affected_versions"]
        )
        symptom_match = _symptom_overlap(
            ticket["description"], issue["symptoms"]
        )
        if version_match and symptom_match:
            candidates.append(
                {
                    "issue_id": issue["issue_id"],
                    "title": issue["title"],
                    "component": issue["component"],
                    "symptoms": issue["symptoms"],
                    "affected_versions": issue["affected_versions"],
                    "workaround": issue["workaround"],
                    "fixed_in_version": issue["fixed_in_version"],
                    "severity": issue["severity"],
                    "match_status": "potential match",
                }
            )
        if len(candidates) >= max_candidates:
            break
    return candidates


# -----------------------------------------------------------------------------
# Refusal / escalation logic
# -----------------------------------------------------------------------------

CRITICAL_KEYWORDS = ("security", "permission", "viewer", "admin")


def check_refusal(
    ticket: dict,
    client: dict | None,
    candidates: list[dict],
    version_mismatch: bool,
) -> dict:
    """
    Apply the refusal/escalation rules and return a decision dict.

    decision:
        "proceed"          -> generate a recommendation
        "flag_mismatch"    -> version mismatch, request human verification
        "no_match"         -> no known issue found, request investigation
        "escalate"         -> critical/sensitive incident, escalate
    """
    # Rule 2.5: critical or sensitive incident
    title_desc = (ticket["title"] + " " + ticket["description"]).lower()
    if ticket["severity"] == "CRITICAL" or any(
        kw in title_desc for kw in CRITICAL_KEYWORDS
    ):
        return {
            "decision": "escalate",
            "reason": (
                "Critical security/permissions incident detected. "
                "Escalate manually to the Security Team."
            ),
        }

    # Rule 2.2: product-version mismatch
    if version_mismatch and client is not None:
        return {
            "decision": "flag_mismatch",
            "reason": (
                f"Conflicting version information "
                f"(Ticket: {ticket['product_version']}, "
                f"Customer: {client['product_version']}). "
                f"Please manually verify the version."
            ),
        }

    # Rule 2.1: no sufficiently supported known-issue match
    if not candidates:
        return {
            "decision": "no_match",
            "reason": (
                "No sufficiently supported known-issue match found. "
                "Recommend further investigation."
            ),
        }

    return {"decision": "proceed", "reason": ""}


# -----------------------------------------------------------------------------
# Main entry point
# -----------------------------------------------------------------------------

def investigate_ticket(ticket_id: str) -> dict:
    """Investigate a ticket and return a structured recommendation."""
    datasets = load_all_datasets()
    tickets = datasets["tickets"]
    clients = datasets["clients"]
    known_issues = datasets["known_issues"]

    ticket_rows = tickets[tickets["ticket_id"] == ticket_id]
    if ticket_rows.empty:
        raise ValueError(f"Ticket not found: {ticket_id}")
    ticket = ticket_rows.iloc[0].to_dict()

    client_rows = clients[clients["client_id"] == ticket["client_id"]]
    client = client_rows.iloc[0].to_dict() if not client_rows.empty else None

    mismatches = detect_version_mismatches(datasets)
    version_mismatch = ticket_id in set(mismatches["ticket_id"])

    candidates = find_candidate_issues(ticket, known_issues)
    refusal = check_refusal(ticket, client, candidates, version_mismatch)

    return {
        "ticket_summary": {
            "ticket_id": ticket["ticket_id"],
            "title": ticket["title"],
            "description": ticket["description"],
            "severity": ticket["severity"],
            "product_version": ticket["product_version"],
        },
        "customer_context": {
            "client_id": ticket["client_id"],
            "company_name": client["company_name"] if client else None,
            "registered_version": client["product_version"] if client else None,
            "sla_tier": client["sla_tier"] if client else None,
            "version_mismatch": version_mismatch,
        },
        "candidate_issues": candidates,
        "refusal": refusal,
    }


def _print_result(result: dict) -> None:
    """Pretty-print the result for the demo."""
    print("=" * 70)
    print(f"Ticket: {result['ticket_summary']['ticket_id']} — "
          f"{result['ticket_summary']['title']}")
    print("=" * 70)
    print(f"Severity: {result['ticket_summary']['severity']}")
    print(f"Ticket version: {result['ticket_summary']['product_version']}")
    ctx = result["customer_context"]
    print(f"Customer: {ctx['company_name']} ({ctx['client_id']})")
    print(f"Registered version: {ctx['registered_version']} "
          f"(SLA: {ctx['sla_tier']})")
    print(f"Version mismatch: {ctx['version_mismatch']}")
    print()
    print(f"Decision: {result['refusal']['decision']}")
    if result["refusal"]["reason"]:
        print(f"Reason: {result['refusal']['reason']}")
    print()
    if result["candidate_issues"]:
        print("Candidate known issues:")
        for c in result["candidate_issues"]:
            print(f"  - {c['issue_id']}: {c['title']}")
            print(f"    Workaround: {c['workaround']}")
            print(f"    Fixed in: {c['fixed_in_version']}")
    else:
        print("Candidate known issues: none")
    print()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: uv run python src/investigate_ticket.py <TICKET_ID>")
        print("Example: uv run python src/investigate_ticket.py TK-001")
        sys.exit(1)
    result = investigate_ticket(sys.argv[1])
    _print_result(result)