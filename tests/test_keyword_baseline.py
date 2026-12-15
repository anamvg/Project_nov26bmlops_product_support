from data.keyword_baseline import find_matching_issues
from data.prepare_ticket import prepare_ticket


def test_keyword_baseline_blocks_version_mismatch():
    prepared_ticket = prepare_ticket("TK-004")

    result = find_matching_issues(prepared_ticket)

    assert result["status"] == "version_mismatch"
    assert result["matches"] == []


def test_keyword_baseline_finds_expected_issue():
    prepared_ticket = prepare_ticket("TK-001")

    result = find_matching_issues(prepared_ticket)

    assert result["status"] == "matches_found"
    assert result["matches"][0]["issue_id"] == "KI-007"
    assert result["matches"][0]["score"] == 8
