import re

from data.load_data import load_all_datasets


def tokenize(text: str) -> set[str]:
    """
    Convert text into a set of lowercase keywords.
    """

    words = re.findall(r"[a-z0-9_]+", text.lower())

    return set(words)

def tokenize_issue(issue: dict) -> set[str]:
    """
    Extract keywords from a known issue's title and symptoms.
    """

    issue_text = issue["title"] + " " + issue["symptoms"]

    return tokenize(issue_text)

def is_issue_version_compatible(
    issue: dict,
    ticket_version: str,
) -> bool:
    """
    Check whether a known issue affects the ticket's product version.
    """

    affected_versions = issue["affected_versions"].split("|")

    return ticket_version in affected_versions
def calculate_keyword_score(
    ticket_keywords: set[str],
    issue_keywords: set[str],
) -> int:
    """
    Calculate the number of keywords shared by a ticket and a known issue.
    """

    common_keywords = ticket_keywords & issue_keywords

    return len(common_keywords)

def find_matching_issues(prepared_ticket: dict) -> dict:
    """
    Find and rank known issues matching a prepared ticket.

    Stop the matching process if the ticket and customer
    product versions are inconsistent.
    """

    version_check = prepared_ticket["version_check"]

    # Do not perform version-dependent matching
    # when the product version is uncertain.
    if version_check["mismatch_detected"]:
        return {
            "status": "version_mismatch",
            "reason": (
                f"Ticket version {version_check['ticket_version']} "
                f"differs from customer version "
                f"{version_check['client_version']}."
            ),
            "matches": [],
        }

    ticket = prepared_ticket["ticket"]

    datasets = load_all_datasets()
    known_issues = datasets["known_issues"]

    ticket_keywords = tokenize(ticket["description"])
    ticket_version = ticket["product_version"]

    matching_issues = []

    for _, issue in known_issues.iterrows():

        if not is_issue_version_compatible(issue, ticket_version):
            continue

        issue_keywords = tokenize_issue(issue)

        score = calculate_keyword_score(
            ticket_keywords,
            issue_keywords,
        )

        if score >0:
            matching_issues.append({
                "issue_id": issue["issue_id"],
                "title": issue["title"],
                "score": score,
            })

    matching_issues.sort(
        key=lambda item: item["score"],
        reverse=True,
    )

    return {
        "status": (
            "matches_found" if matching_issues else "no_match"
        ),
        "reason": None,
        "matches": matching_issues,
    }
def find_matching_issues_unfiltered(
    ticket_description: str,
    min_score: int = 1,
) -> list[dict]:

    """
    Rank known issues by keyword overlap.

    This diagnostic function does not filter by product version.
    It must not be used for version-dependent recommendations.
    """

    datasets = load_all_datasets()
    known_issues = datasets["known_issues"]

    ticket_keywords = tokenize(ticket_description)

    matching_issues = []

    for _, issue in known_issues.iterrows():

        issue_keywords = tokenize_issue(issue)

        score = calculate_keyword_score(
            ticket_keywords,
            issue_keywords,
        )
        if score >= min_score:
#        if score >0:
            matching_issues.append({
                "issue_id": issue["issue_id"],
                "title": issue["title"],
                "score": score,
            })

    matching_issues.sort(
        key=lambda item: item["score"],
        reverse=True,
    )

    return matching_issues
