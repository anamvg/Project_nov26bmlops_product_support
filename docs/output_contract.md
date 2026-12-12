# Output Contract — Nexus AI Support Assistant

## 1. Purpose

Define the structure and required information returned by the Nexus AI Support Assistant after investigating an incoming support ticket.

The output must provide technical support agents with an evidence-based internal recommendation. It must distinguish verified information from potential matches and uncertain conclusions.

## 2. Output Structure

The assistant will return six sections.

### 2.1 Ticket Summary

- Ticket identifier, when available.
- Short summary of the reported problem.
- Relevant technical component or error message, when identifiable.
- Reported ticket severity, when available.

### 2.2 Customer and Product Context

- Customer identifier and company name, when available.
- Product version reported in the ticket.
- Customer's registered product version, when available.
- SLA tier, when available.
- Product-version mismatch warnings.

### 2.3 Potential Known-Issue Matches

For each potential match:

- Known issue ID.
- Issue title.
- Relevant component.
- Matching symptoms or error messages.
- Affected product versions.
- Fixed version, when documented.
- Explanation of why the issue may be relevant.
- Match status: potential match, no sufficiently supported match, or requires human review.

The assistant must not present a potential match as a confirmed diagnosis.

### 2.4 Supporting Technical Evidence

- Source document name.
- Relevant section or passage.
- Documented technical explanation.
- Applicable product version, when known.
- Documented workaround or solution, when available.

The assistant must not invent technical instructions or workarounds.

### 2.5 Suggested Next Steps

Provide practical investigative steps for the support agent based on the available evidence.

Suggestions must be traceable to the supplied data or technical documentation.

### 2.6 Uncertainty and Human Review

Explicitly identify:

- Missing ticket or customer information.
- Conflicting product-version information.
- Insufficient evidence for a reliable issue match.
- Contradictory or outdated documentation.
- Critical or sensitive incidents requiring specialist review.

When evidence is insufficient, the assistant must abstain from making unsupported recommendations.

## 3. Output Requirements

The output must:

1. Be clear and understandable to technical support agents.
2. Distinguish facts retrieved from source data from AI-generated interpretations.
3. Include references to the evidence supporting potential matches.
4. Identify missing or conflicting information.
5. Avoid unsupported technical conclusions.
6. Keep the final decision with the human support agent.

## 4. Output Format

The initial implementation may present the recommendation as a structured Python dictionary or JSON object.

A user-friendly report can be generated from this structure later.

## 5. Scope Limitations

The assistant produces internal recommendations only.

It does not automatically send customer communications, execute production changes, or independently resolve support tickets.
