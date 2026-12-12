from data.load_data import load_all_datasets


def find_matching_issues(ticket: dict) -> list[dict]:
    """
    Find known issues matching a support ticket.
    """

    datasets = load_all_datasets()

    known_issues = datasets["known_issues"]

    ticket_description = ticket["description"]
    ticket_version = ticket["product_version"]

    matching_issues = []

    for _, issue in known_issues.iterrows():
        issue_symptoms = issue["symptoms"]
        affected_versions = issue["affected_versions"].split("|")

        symptom_match = (
            issue_symptoms.lower() in ticket_description.lower()
        )
        version_match = ticket_version in affected_versions
        if symptom_match:
            matching_issues.append({
                "issue_id": issue["issue_id"],
                "title": issue["title"],
                "symptoms": issue_symptoms,
                "affected_versions": affected_versions,
                "fixed_in_version": issue["fixed_in_version"],
                "severity": issue["severity"],
                "symptom_match": True,
                "version_affected": bool(version_match),
            })
    return matching_issues
