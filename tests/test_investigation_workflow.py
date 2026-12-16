from investigation.workflow import investigate_ticket


def test_investigate_ticket_returns_expected_structure():
    result = investigate_ticket("TK-001")

    assert result["request"]["ticket_id"] == "TK-001"
    assert result["ticket"]["ticket_id"] == "TK-001"

    assert "customer" in result
    assert "version_check" in result
    assert "known_issue_investigation" in result
    assert "technical_evidence" in result
    assert "human_review" in result

    assert result["human_review"]["required"] is True
    assert result["version_check"]["mismatch_detected"] is False

    assert (
        "Technical evidence applicability to the reported product "
        "version has not been verified." not in result["human_review"]["reasons"]
    )
    

def test_investigate_ticket_flags_version_mismatch():
    result = investigate_ticket("TK-004")

    assert result["version_check"]["mismatch_detected"] is True

    assert result["known_issue_investigation"]["status"] == "version_mismatch"

    assert result["human_review"]["required"] is True

    assert (
        "Technical evidence applicability to the reported product "
        "version has not been verified." in result["human_review"]["reasons"]
    )
    assert (
        "Technical evidence applicability to the reported "
        "product version has not been verified."
        in result["uncertainties"]
    )

def test_investigate_ticket_returns_technical_evidence():
    result = investigate_ticket("TK-001")

    assert isinstance(result["technical_evidence"], list)
    assert len(result["technical_evidence"]) > 0


def test_critical_security_incident_requires_specialist_review():
    result = investigate_ticket("TK-014")

    investigation = result["known_issue_investigation"]

    assert result["human_review"]["required"] is True

    assert (
        "Critical or security-related incident requires specialist review."
        in result["human_review"]["reasons"]
    )

    assert investigation["status"] == "specialist_review_required"

    # Weak matches must not be presented as actionable candidates.
    assert investigation["matches"] == []

    # Preserve the original matches for diagnostics.
    assert len(investigation["diagnostic_matches"]) > 0

    assert any(
        "safe resolution" in uncertainty
        for uncertainty in result["uncertainties"]
    )

    assert any(
        "Security Team" in step
        for step in result["next_steps"]
    )
