# Nexus AI Support Assistant

An AI-assisted support system that helps technical support agents investigate incoming Nexus Platform support tickets and prepare evidence-based internal recommendations.

## Table of Contents

- [Project Objective](#project-objective)
- [Scope and Boundaries](#scope-and-boundaries)
- [Data Sources](#data-sources)
- [Architecture Overview](#architecture-overview)
- [Input Contract](#input-contract)
- [Output Contract](#output-contract)
- [Refusal and Escalation Rules](#refusal-and-escalation-rules)
- [Test Cases](#test-cases)
- [Evaluation Criteria](#evaluation-criteria)
- [Baseline and Success Metrics](#baseline-and-success-metrics)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Team](#team)

---

## Project Objective

Develop an AI-assisted support system that helps technical support agents investigate incoming Nexus Platform support tickets and prepare evidence-based internal recommendations.

The system identifies potential matches between ticket descriptions and documented known issues by considering reported symptoms, technical components, customer information and product-version compatibility. It also retrieves relevant information from the available technical documentation.

**The system is an assistant, not an autonomous support decision-maker.**
Support agents remain responsible for validating findings, approving recommendations and communicating with customers.

For full details, see [`docs/project_scope.md`](docs/project_scope.md).

---

## Scope and Boundaries

### In Scope (MVP)
- Local CSV datasets and Markdown documentation.
- Deterministic data validation (version checks, customer lookups).
- Known-issue matching based on symptoms, component and version.
- Retrieval of relevant technical documentation.
- Structured internal recommendation output.
- Explicit refusal and escalation for uncertain or critical cases.

> **No external API required:** The MVP works entirely with the supplied local CSV data and Markdown documents. An LLM is optional and only used for draft response generation. Without an LLM, the system still identifies known issues, cites sources and suggests documented workarounds.

### Out of Scope (MVP)
- Live ticketing-system integrations.
- Automatic customer communication.
- Autonomous ticket resolution or production changes.
- SLA breach prediction.
- Docker, API gateway, Kubernetes, or complex deployment infrastructure.

---

## Data Sources

The MVP uses the following local data sources:

| Source | Description |
| :--- | :--- |
| `data/tabular_data/tickets.csv` | Support tickets with client_id, product_version, title, description, severity, status, category, resolution_id |
| `data/tabular_data/clients.csv` | Customer information, registered product version, SLA tier |
| `data/tabular_data/known_issues.csv` | Issue IDs, affected versions, symptoms, components, workarounds, fixed versions, severity |
| `data/tabular_data/product_versions.csv` | Product release information and support status |
| `data/tabular_data/sla_matrix.csv` | Response, resolution and escalation targets |
| `data/source_documents/` | Markdown documentation: installation guides, release notes, API reference, common errors FAQ |

---

## Architecture Overview

The initial architecture follows a **controlled Workflow** using deterministic data validation and retrieval, with an LLM used only where it provides measurable value in interpreting tickets or preparing recommendations.

> **Optional LLM:** The MVP works without any external API. An LLM is optional and only used for draft response generation. If no LLM is configured, the system falls back to deterministic retrieval only

```mermaid
---
config:
  flowchart:
    wrappingWidth: 450
---
flowchart TD
    A["Ticket Input"] --> B["Input Validation<br/><i>title/description present, client_id exists, version valid, ticket version vs. registered version</i>"]
    B --> C["Customer Context Retrieval<br/><i>registered version, SLA tier from clients.csv</i>"]
    C --> D["Known-Issue Matching<br/><i>deterministic filter by version/component + symptom similarity</i>"]
    D --> E["Documentation Retrieval<br/><i>relevant passages from Markdown docs</i>"]
    E --> F["Recommendation Generation<br/><i>structured JSON output; optional LLM-assisted draft</i>"]
    F --> G["Human Review"]
```

**Cross-cutting concern: Refusal & Escalation Check**

The refusal/escalation logic is **not** a single step at the end. It is a cross-cutting concern that can trigger after **any** phase:

- After **Input Validation**: missing title/description, unknown client_id, invalid version → refuse / request missing info.
- After **Customer Context**: version mismatch between ticket and registered version → flag and request human verification.
- After **Known-Issue Matching**: no sufficiently supported match → abstain from recommendation.
- After **Documentation Retrieval**: contradictory or outdated documentation → flag and request human validation.
- At any point: critical or sensitive incident detected → immediate escalation, no automated recommendation.
- At any point: missing SLA definition → report, do not interpolate.

See [`docs/refusal_escalation_rules.md`](docs/refusal_escalation_rules.md) for the full rules.

*(Note: This is a conceptual overview. The exact implementation may evolve during development.)*

---

## Input Contract

The system accepts the following ticket information:

| Field | Requirement | Description |
| :--- | :--- | :--- |
| `ticket_id` | Recommended | Unique ticket identifier |
| `title` | Required | Short description of the reported problem |
| `description` | Required | Detailed description of the issue |
| `client_id` | Strongly recommended | Customer identifier used to retrieve customer context |
| `product_version` | Strongly recommended | Product version reported for the ticket |
| `severity` | Optional | Reported ticket severity |
| `date` | Optional | Ticket creation date |

**Input Validation Rules:**
1. Check that title and description are present and non-empty.
2. Check whether the customer ID exists when supplied.
3. Validate product-version references against `product_versions.csv`.
4. Compare ticket product version with the customer's registered version when both are available.
5. Flag missing or inconsistent information rather than silently assuming a value.

For full details, see [`docs/input_contract.md`](docs/input_contract.md).

---

## Output Contract

The assistant returns a structured internal recommendation with six sections:

1. **Ticket Summary** – Ticket ID, problem summary, technical component, reported severity.
2. **Customer and Product Context** – Customer ID, company name, ticket version, registered version, SLA tier, mismatch warnings.
3. **Potential Known-Issue Matches** – Issue ID, title, component, matching symptoms, affected versions, fixed version, match status (potential / no match / requires human review).
4. **Supporting Technical Evidence** – Source document, relevant section, documented workaround, applicable version.
5. **Suggested Next Steps** – Practical investigative steps traceable to supplied data.
6. **Uncertainty and Human Review** – Missing info, conflicting versions, insufficient evidence, critical incidents.

For full details, see [`docs/output_contract.md`](docs/output_contract.md).

---

## Refusal and Escalation Rules

The system must abstain from providing a technical recommendation or escalate in the following cases:

| Condition | System Behaviour |
| :--- | :--- |
| **No sufficiently supported known-issue match** | Report no match, do not invent an issue ID, recommend further investigation. |
| **Product-version mismatch** | Display both versions, flag inconsistency, do not silently select one version. |
| **Missing information** | Identify missing info, continue with reliable tasks, avoid dependent conclusions. |
| **Contradictory or outdated documentation** | Identify conflicting sources, report document versions, request human validation. |
| **Critical or sensitive incidents** | Flag for immediate human review, do not provide unverified workaround as definitive solution. |
| **Missing SLA definition** | Report no SLA target defined, do not invent or interpolate. |

**General Safety Principles:**
- Distinguish documented facts from inferred conclusions.
- Never invent issue IDs, technical instructions or SLA targets.
- Communicate uncertainty explicitly.
- Preserve source references for technical recommendations.
- Request human validation when evidence is insufficient or conflicting.
- Never send customer communications automatically.
- Never execute production changes.

For full details, see [`docs/refusal_escalation_rules.md`](docs/refusal_escalation_rules.md).

---

## Test Cases

The MVP is evaluated against three test cases covering nominal, ambiguous and invalid scenarios:

| Test Case | Ticket | Scenario | What it proves |
| :--- | :--- | :--- | :--- |
| **1. Nominal** | TK-001 | Known issue detected | System finds KI-007, cites source, suggests workaround, drafts response. |
| **2. Ambiguous** | TK-007 | Product-version mismatch | System detects conflict (ticket: 2.4.2 vs. customer: 3.1.0), flags it, does not guess. |
| **3. Invalid / Refusal** | TK-014 | Critical / unknown issue | System finds no known-issue match, flags critical security case, escalates to human. |

For full details (input, expected behaviour, success criteria), see [`docs/test_cases.md`](docs/test_cases.md).

---

## Evaluation Criteria

The MVP is evaluated using the following dimensions:

1. **Known-issue identification:** Does the system identify the expected known issue when sufficient evidence is available?
2. **Version validation:** Does it correctly identify product-version compatibility and inconsistencies?
3. **Documentation retrieval:** Does it retrieve relevant technical documentation and supporting evidence?
4. **Recommendation quality:** Are the suggested investigative steps supported by the available evidence?
5. **Safe abstention:** Does it recognize insufficient or conflicting evidence and request human validation?

---

## Baseline and Success Metrics

**Status: To be determined.**

> This section is a placeholder and will be updated once the baseline measurement is completed.

---

## Getting Started

### Option 1: Running with Docker

#### Running the CLI & Tests

Build the production image and run a ticket investigation:
Build the production image and run a ticket investigation:

```bash
docker compose build nexus-assistant
docker compose run --rm nexus-assistant TK-001
```

Run the test suite inside the test container:

```bash
docker compose build nexus-test
docker compose run --rm nexus-test
```

#### Running the API

Start the FastAPI service:

```bash
docker compose up nexus-api
```

Once running, open [http://localhost:8000/docs](http://localhost:8000/docs) in your browser for the interactive Swagger UI.

Example request:

```bash
curl -X POST http://localhost:8000/investigate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: dev-secret-key" \
  -d '{"ticket_id": "TK-001"}'
```

### Option 2: Local Installation

#### Prerequisites

- Python ≥ 3.12
- [`uv`](https://docs.astral.sh/uv/) package manager

#### Installation

1. **Clone the repository**
   ```bash
   git clone [https://github.com/anamvg/Project_nov26bmlops_product_support.git](https://github.com/anamvg/Project_nov26bmlops_product_support.git)
   cd Project_nov26bmlops_product_support
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Activate the virtual environment** (in VS Code, select `.venv/bin/python` as interpreter)
   ```bash
   source .venv/bin/activate
   ```

#### Environment Variables

Copy `.env.example` to `.env` and fill in the required values:

```bash
cp .env.example .env
```

> [!IMPORTANT]
> Never commit `.env` to version control.

#### Running the MVP

> *To be implemented — the entry point will accept a ticket input and produce a structured recommendation.*

Planned usage:

```bash
uv run python src/main.py --ticket-id TK-001
```

#### Running the API

Start the local FastAPI server with auto-reload:

```bash
uv run uvicorn src.api.main:app --reload
```

Once running, open [http://localhost:8000/docs](http://localhost:8000/docs) in your browser for the interactive Swagger UI.

Example request:

```bash
curl -X POST http://localhost:8000/investigate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: dev-secret-key" \
  -d '{"ticket_id": "TK-001"}'
```

## Project Structure

```text
Project_nov26bmlops_product_support/
├── data/
│   ├── evaluation_sets/
│   │   └── eval_tickets.csv
│   ├── source_documents/
│   │   ├── api_reference.md
│   │   ├── common_errors_faq.md
│   │   ├── installation_guide_v2.md
│   │   ├── installation_guide_v3.md
│   │   └── release_notes_v3.md
│   └── tabular_data/
│       ├── clients.csv
│       ├── known_issues.csv
│       ├── product_versions.csv
│       ├── sla_matrix.csv
│       └── tickets.csv
├── docs/
│   ├── input_contract.md
│   ├── output_contract.md
│   ├── project_scope.md
│   ├── refusal_escalation_rules.md
│   └── test_cases.md
├── reports/
│   ├── figures/                  # generated plots from data exploration (.png)
│   └── EDA.md
├── src/
│   ├── data/
│   │   ├── __init__.py
│   │   ├── load_data.py
│   │   └── validate_data.py
│   ├── plots/
│   │   └── plot_*.py
│   ├── check_*.py
│   ├── explore_*.py
│   ├── investigate_ticket.py
│   └── test_data_*.py
├── tests/
│   ├── __init__.py
│   └── test_mvp.py
├── .env.example
├── .gitignore
├── .python-version
├── project_brief.md
├── pyproject.toml
├── README.md
└── uv.lock
```

reports/figures/ contains generated plots from the data exploration phase. Individual files are not listed here.

## Team
This project is developed collaboratively by two team members. Both are learning the required tools and methods together and share responsibility for all aspects of the project.

## License
*(To be determined)*
