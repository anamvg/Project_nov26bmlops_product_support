from data.prepare_ticket import prepare_ticket
from data.match_known_issues import find_matching_issues


# Prepare the ticket.
prepared = prepare_ticket("TK-004")

# Extract the ticket information.
ticket = prepared["ticket"]

# Find matching known issues.
matches = find_matching_issues(ticket)

print("MATCHING KNOWN ISSUES")
for match in matches:
    print(match)
