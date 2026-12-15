# ADR 004: Require Human Approval for Support Recommendations

- **Status:** Accepted
- **Date:** 2026-12-14

## Context

The Nexus AI Support Assistant prepares internal recommendations to help technical support agents investigate incoming tickets.

However, technical support decisions can affect customers, service availability and production systems.

The assistant may encounter:
- Conflicting product-version information.
- Insufficient evidence for a known-issue match.
- Missing or contradictory technical documentation.
- Critical security or permission-related incidents.
- Missing SLA information.

Automatically accepting or communicating recommendations in these situations could lead to unsupported or unsafe decisions.

The project therefore requires a clear separation between AI-assisted investigation and human responsibility.

## Decision

A human support agent must review and approve recommendations before they are communicated to customers or used for operational decisions.

The assistant may:
1. Investigate incoming support tickets.
2. Retrieve relevant known issues and technical documentation.
3. Identify version conflicts, missing information and uncertainty.
4. Prepare structured internal recommendations.
5. Suggest next investigative steps.

The assistant must not:
- Automatically send customer communications.
- Make final support decisions independently.
- Execute production changes.
- Present uncertain or unsupported findings as confirmed conclusions.

Cases involving critical incidents, conflicting information or insufficient evidence must be explicitly flagged for human review.

The system must distinguish between generated recommendations and human-approved decisions.

## Alternatives Considered

### Fully autonomous support resolution

We considered allowing the assistant to resolve tickets and communicate directly with customers.

We rejected this approach because the MVP requires human accountability, particularly when evidence is incomplete or an incident is sensitive.

### Human review and approval

We selected this approach because it preserves the support agent's responsibility while allowing the assistant to reduce investigation effort and organize technical evidence.

## Consequences

### Positive consequences

- Support agents retain responsibility for final decisions.
- Unsupported recommendations are less likely to be used without verification.
- Uncertain and critical cases receive explicit human attention.
- Customer communication remains under human control.
- The system's behaviour can be evaluated against clear approval requirements.

### Trade-offs and limitations

- Human review adds time to the support workflow.
- The system needs an explicit way to represent review and approval status.
- Recommendations may remain pending until an agent reviews them.
- Human approval does not guarantee that every recommendation is technically correct.

## Implementation Notes

The requirement for human oversight is documented in `docs/project_scope.md` and `docs/output_contract.md`.

An explicit human-review and approval mechanism must still be implemented and tested in the application.

The system must record whether a recommendation is pending review, approved or rejected.

No recommendation may be treated as human-approved merely because the LLM generated it.
