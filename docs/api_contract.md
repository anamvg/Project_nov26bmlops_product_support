# Investigation Workflow API Contract

## 1. Purpose

This document defines the input and output contract of the existing ticket investigation workflow.

The API will expose the investigation workflow through a validated HTTP interface.

## 2. Input contract

### 2.1 Current workflow input

The existing Python function `investigate_ticket(ticket_id)` accepts one argument:

| Field | Type | Description |
|---|---|---|
| ticket_id | string | Unique identifier of the support ticket to investigate |

Example Python call:

```python
investigate_ticket("TK-001")
```

### 2.2 Planned API request

The FastAPI endpoint will accept a JSON request body:

```json
{
  "ticket_id": "TK-001"
}
```

The API will validate the request before passing the ticket identifier to the investigation workflow.

## 3. Current workflow output

The function `investigate_ticket(ticket_id)` returns a dictionary with the following fields.

| Field | Type | Description |
|---|---|---|
| request | object | Identifies the investigated ticket |
| ticket | object | Ticket information |
| customer | object | Customer information |
| version_check | object | Ticket/customer version comparison |
| known_issue_investigation | object | Potential known-issue matches |
| technical_evidence | list | Retrieved technical documentation |
| uncertainties | list | Unresolved uncertainties |
| next_steps | list | Recommended actions for the support agent |
| human_review | object | Mandatory human-review requirement and reasons |

### 3.1 Nested output fields

The current workflow returns the following nested structures.

**request**
- `ticket_id`: string

**ticket**
- `ticket_id`: string
- `title`: string
- `description`: string
- `severity`: string
- `status`: string
- `category`: string
- `product_version`: string

**customer**
- `client_id`: string
- `product_version`: string
- `sla_tier`: string

**version_check**
- `mismatch_detected`: boolean
- `ticket_version`: string
- `client_version`: string

**known_issue_investigation**
- `status`: string (`matches_found`, `no_match`, or `version_mismatch`)
- `reason`: string or null
- `matches`: list of objects containing:
  - `issue_id`: string
  - `title`: string
  - `score`: integer

**technical_evidence**

A list of objects containing:
- `source`: string
- `section`: string
- `content`: string
- `score`: integer
- `matching_keywords`: list of strings

**uncertainties**

A list of strings describing unresolved questions or limitations.

**next_steps**

A list of strings containing recommended actions for the support agent.

**human_review**
- `required`: boolean
- `reasons`: list of strings

## 4. Important behavior

- A ticket/customer version mismatch blocks known-issue matching.
- Technical documentation can still be retrieved when a version mismatch exists.
- Retrieved evidence must not be assumed applicable until its version compatibility is verified.
- Human review is always required before final decisions or customer communication.
- The workflow does not send customer communications or make autonomous support decisions.

## 5. Future API requirements

The API will additionally provide:

- A unique `request_id`.
- Input and output validation using Pydantic.
- Server-side configuration for provider secrets.
- A defined fallback behavior when an investigation step fails.
- Request-level execution traces.

These features are requirements for the API implementation and are not yet implemented in the current workflow.
