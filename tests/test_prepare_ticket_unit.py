from data.prepare_ticket import prepare_ticket


def test_prepare_ticket_returns_correct_ticket_id():
    result = prepare_ticket("TK-001")

    assert result["ticket"]["ticket_id"] == "TK-001"


def test_prepare_ticket_detects_no_version_mismatch():
    result = prepare_ticket("TK-001")

    assert result["version_check"]["mismatch_detected"] is False


def test_prepare_ticket_detects_version_mismatch():
    result = prepare_ticket("TK-004")

    assert result["version_check"]["mismatch_detected"] is True
