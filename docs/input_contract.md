# Input Contract — Nexus AI Support Assistant

## 1. Purpose

Define the information required by the Nexus AI Support Assistant to investigate a support ticket and prepare an evidence-based internal recommendation.

## 2. Ticket Input

The MVP will accept the following ticket information:

| Field | Requirement | Description |
|---|---|---|
| `ticket_id` | Recommended | Unique ticket identifier |
| `title` | Required | Short description of the reported problem |
| `description` | Required | Detailed description of the issue |
| `client_id` | Strongly recommended | Customer identifier used to retrieve customer context |
| `product_version` | Strongly recommended | Product version reported for the ticket |
| `severity` | Optional | Reported ticket severity |
| `date` | Optional | Ticket creation date |

The ticket fields are based on the supplied `tickets.csv` dataset.

## 3. Retrieved Context

The system will retrieve additional information from the supplied data sources:

- **clients.csv:** customer information, registered product version and SLA tier.
- **known_issues.csv:** issue IDs, affected versions, symptoms, components, workarounds and fixed versions.
- **product_versions.csv:** product release information and support status.
- **sla_matrix.csv:** response, resolution and escalation targets.
- **Markdown documentation:** technical instructions, API information, common errors and release notes.

## 4. Input Validation

Before investigating the ticket, the system must:

1. Check that the ticket title and description are present and non-empty.
2. Check whether the customer ID exists when supplied.
3. Validate product-version references against the available version catalogue.
4. Compare the ticket product version with the customer's registered version when both are available.
5. Flag missing or inconsistent information rather than silently assuming a value.

## 5. Important Constraints

- The system must not invent missing customer or product information.
- A product-version mismatch must be flagged for human verification.
- Missing severity must not be automatically interpreted as LOW.
- The system must not use historical `resolution_id` values as input when evaluating known-issue identification, because this could reveal the expected answer.
- SLA targets may be retrieved from the SLA matrix, but SLA breach prediction is outside the initial scope.

## 6. Input Sources

The initial MVP will use the supplied local CSV files and Markdown documentation. Live ticketing-system integrations are not included in the initial implementation.
