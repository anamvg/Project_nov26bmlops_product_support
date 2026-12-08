
from data.load_data import load_all_datasets


def prepare_ticket(ticket_id: str) -> dict:
    """
    Prepare all relevant structured information for one support ticket.
    """

    datasets = load_all_datasets()

    tickets = datasets["tickets"]
    clients = datasets["clients"]

    # Find the requested ticket.
    ticket = tickets[tickets["ticket_id"] == ticket_id]

    if ticket.empty:
        raise ValueError(f"Ticket not found: {ticket_id}")

    # Extract the ticket information.
    ticket = ticket.iloc[0]

    # Find the customer associated with this ticket.
    client = clients[clients["client_id"] == ticket["client_id"]]

    if client.empty:
        raise ValueError(
            f"Client not found: {ticket['client_id']}"
        )

    client = client.iloc[0]

    # Check whether the ticket and client versions are different.
    version_mismatch = (
        ticket["product_version"] != client["product_version"]
    )

    # Prepare the structured output.
    result = {
        "version_check": {
            "mismatch_detected": bool(version_mismatch),
            "ticket_version": ticket["product_version"],
            "client_version": client["product_version"],
        },
        "ticket": {
            "ticket_id": ticket["ticket_id"],
            "title": ticket["title"],
            "description": ticket["description"],
            "severity": ticket["severity"],
            "status": ticket["status"],
            "category": ticket["category"],
            "product_version": ticket["product_version"],
        },
        "client": {
            "client_id": client["client_id"],
            "product_version": client["product_version"],
            "sla_tier": client["sla_tier"],
        },
    }

    return result
