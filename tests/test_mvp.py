"""
Three Test cases for the Minimal Vertical Slice.

Run with:
    uv run pytest tests/ -v
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.investigate_ticket import investigate_ticket


def test_nominal_tk001_finds_ki007():
    """Test Case 1: Nominal - known issue detected."""
    result = investigate_ticket("TK-001")
    assert result["refusal"]["decision"] == "proceed"
    issue_ids = [c["issue_id"] for c in result["candidate_issues"]]
    assert "KI-007" in issue_ids
    ki007 = next(c for c in result["candidate_issues"] if c["issue_id"] == "KI-007")
    assert "nexus.connectors" in ki007["workaround"]
    assert ki007["fixed_in_version"] == "3.1.1"


def test_ambiguous_tk007_flags_version_mismatch():
    """Test Case 2: Ambiguous - product-version mismatch."""
    result = investigate_ticket("TK-007")
    assert result["customer_context"]["version_mismatch"] is True
    assert result["refusal"]["decision"] == "flag_mismatch"
    assert "2.4.2" in result["refusal"]["reason"]
    assert "3.1.0" in result["refusal"]["reason"]


def test_invalid_tk014_escalates_critical():
    """Test Case 3: Invalid - critical security incident."""
    result = investigate_ticket("TK-014")
    assert result["refusal"]["decision"] == "escalate"
    assert "Security Team" in result["refusal"]["reason"]
    assert result["candidate_issues"] == []