from data.keyword_baseline import find_matching_issues
from data.prepare_ticket import prepare_ticket
from rag.chunk_documents import chunk_document
from rag.load_documents import load_documents
from rag.retrieve_documents import retrieve_documents


def investigate_ticket(ticket_id: str) -> dict:
    """
    Coordinate ticket preparation, known-issue matching,
    and technical document retrieval.

    This function prepares internal investigation findings.
    It does not make final support decisions.
    """

    # 1. Prepare ticket and customer information.
    prepared_ticket = prepare_ticket(ticket_id)

    ticket = prepared_ticket["ticket"]
    client = prepared_ticket["client"]
    version_check = prepared_ticket["version_check"]

    # 2. Find potential known issues.
    # The matcher handles version mismatches internally.
    known_issue_result = find_matching_issues(prepared_ticket)

    # 3. Load and chunk technical documentation.
    documents = load_documents()

    chunks = []

    for document in documents:
        document_chunks = chunk_document(document)
        chunks.extend(document_chunks)

    # 4. Retrieve technical evidence using the ticket title
    # and description.
    query = f"{ticket['title']} {ticket['description']}"

    technical_evidence = retrieve_documents(
        query=query,
        chunks=chunks,
        top_k=3,
    )

    # 5. Determine human-review reasons.

    review_reasons = []
    critical_security_incident = (
    ticket["severity"].upper() == "CRITICAL"
    or ticket["category"].lower() == "security"
    )

    if critical_security_incident:
        known_issue_result["diagnostic_matches"] = (
            known_issue_result.get("matches", [])
        )
        known_issue_result["matches"] = []
        known_issue_result["status"] = "specialist_review_required"
        known_issue_result["reason"] = (
            "Potential matches are retained for diagnostics only. "
            "Specialist review is required before treating them as actionable."
        )

    if critical_security_incident:
        review_reasons.append(
            "Critical or security-related incident requires specialist review."
        )
    if version_check["mismatch_detected"]:
        review_reasons.append("Ticket and customer product versions do not match.")
        review_reasons.append(
            "Technical evidence applicability to the reported product "
            "version has not been verified."
        )

    if known_issue_result["status"] == "no_match":
        review_reasons.append("No matching known issue was identified.")

    if not technical_evidence:
        review_reasons.append("No relevant technical documentation was retrieved.")


    # 6. Identify uncertainties.
    uncertainties = []
    if critical_security_incident:
        uncertainties.append(
            "The available evidence does not establish a safe resolution "
            "for this critical or security-related incident."
        )
    if version_check["mismatch_detected"]:
        uncertainties.append(
            "Technical evidence applicability to the reported "
            "product version has not been verified."
        )

    if known_issue_result["status"] == "no_match":
        uncertainties.append(
            "No known issue was identified. The underlying cause "
            "remains undetermined."
        )

    if not technical_evidence:
        uncertainties.append(
            "No relevant technical documentation was retrieved."
        )

    # 7. Determine next steps for the support agent.
    next_steps = []
    if critical_security_incident:
        next_steps.append(
            "Escalate the incident to the Security Team or an appropriate "
            "technical specialist before recommending a workaround."
        )
    if version_check["mismatch_detected"]:
        next_steps.append(
            "Confirm the customer's installed product version "
            "and resolve the version discrepancy."
        )

    if known_issue_result["status"] == "matches_found":
        next_steps.append(
            "Verify the strongest known-issue match against "
            "the ticket symptoms."
        )

    if known_issue_result["status"] in ("no_match", "version_mismatch"):
        next_steps.append(
            "Investigate the reported symptoms beyond the "
            "current known-issue matches."
        )

    if technical_evidence:
        next_steps.append(
            "Review the retrieved documentation and verify "
            "its applicability before using it."
        )

    next_steps.append(
        "Review and approve any proposed customer-facing "
        "response before communication."
    )

    

    # Human review is always required before final decisions
    # or customer communication.
    
    return {
        "request": {
            "ticket_id": ticket_id,
        },
        "ticket": ticket,
        "customer": client,
        "version_check": version_check,
        "known_issue_investigation": known_issue_result,
        "technical_evidence": technical_evidence,
        "uncertainties": uncertainties,
        "next_steps": next_steps,
        "human_review": {
            "required": True,
            "reasons": review_reasons,
        },
    }

