# ADR 001: Use a Controlled Workflow Instead of an Autonomous Agent

- **Status:** Accepted
- **Date:** 2026-12-14

## Context

The Nexus AI Support Assistant helps technical support agents investigate incoming support tickets.

The system needs to combine:
- Ticket information and customer context.
- Product-version compatibility.
- Known-issue matching.
- Relevant technical documentation retrieved using RAG.
- Evidence-based internal recommendations.

Some decisions, such as product-version compatibility, severity classification and SLA rules, must be deterministic and reproducible.

The system must also handle uncertainty safely. For example, when product versions conflict or evidence is insufficient, it must flag the situation for human review rather than generate an unsupported recommendation.

The assistant supports investigation and decision-making but does not replace the human support agent.

## Decision

We will implement a controlled, predefined workflow instead of an autonomous agent.

The workflow will use:

1. **Deterministic Python logic** for input validation, customer lookup, product-version checks, severity classification and SLA rules.
2. **Retrieval-Augmented Generation (RAG)** to retrieve relevant known-issue information and technical documentation.
3. **An LLM** to prepare structured, evidence-based internal recommendations using the available information.
4. **Human review and approval** before recommendations are communicated to customers or used to make operational decisions.

The LLM must not override deterministic business rules or safety restrictions.

The workflow must explicitly identify missing information, conflicting evidence and situations requiring escalation.

## Alternatives Considered

### Autonomous agent

An autonomous agent could independently decide which tools to call and determine its next actions.

We rejected this approach because the MVP requires predictable, reproducible behaviour, particularly for version compatibility, severity and SLA rules. Autonomous execution would introduce unnecessary complexity and make it harder to demonstrate control over decisions.

### LLM-only implementation

An LLM-only system could process tickets and generate recommendations without separate deterministic rules or document retrieval.

We rejected this approach because the system needs reliable business-rule enforcement, traceable technical evidence and controlled handling of uncertainty.

### Controlled workflow

We selected this approach because it separates deterministic business rules, document retrieval, language generation and human responsibility.

## Consequences

### Positive consequences

- Business rules are explicit and reproducible.
- Technical recommendations can be supported by retrieved evidence.
- Version conflicts and insufficient evidence can trigger human review.
- The system is easier to test and evaluate.
- Human agents retain responsibility for final decisions and customer communication.

### Trade-offs and limitations

- The workflow is less flexible than a fully autonomous agent.
- New investigation paths may require explicit workflow changes.
- RAG retrieval quality depends on the available documentation and retrieval method.
- LLM-generated recommendations still require validation.
- Human review adds a step to the process but is necessary for the intended safety boundaries.

## Scope

This decision applies to the MVP of the Nexus AI Support Assistant.

The MVP will not autonomously communicate with customers, execute production changes or make final support decisions.
