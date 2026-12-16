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
