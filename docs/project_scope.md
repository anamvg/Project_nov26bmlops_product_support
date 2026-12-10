# Project Objective — Nexus AI Support Assistant

## Primary Objective

Develop an AI-assisted support system that helps technical support agents investigate incoming Nexus Platform support tickets and prepare evidence-based internal recommendations.

The system will identify potential matches between ticket descriptions and documented known issues by considering reported symptoms, technical components, customer information and product-version compatibility.

It will also retrieve relevant information from the available technical documentation, including installation guides, release notes, the API reference and the common errors FAQ.

## MVP Priority

The MVP will prioritize the investigation of incoming support tickets and the identification of potentially known issues.

It will help support agents by combining ticket information, customer context, product-version checks, known-issue records and relevant technical documentation.

The system will prepare internal recommendations for human review. Sensitive escalations and all external customer communications will remain under human control.

## Expected Outcome

For each incoming ticket, the system should produce a structured internal recommendation containing:

1. A summary of the reported problem and relevant ticket information.
2. Customer context, including registered product version and SLA tier when available.
3. Potentially matching known issues, including issue IDs and supporting reasons.
4. Relevant technical documentation references and documented workarounds.
5. Product-version compatibility information.
6. Uncertainties, inconsistencies or missing information.
7. Suggested next investigative steps for the support agent.

## Human Oversight

The system is an assistant, not an autonomous support decision-maker.

Support agents remain responsible for validating findings, approving recommendations and communicating with customers.

The system must flag ambiguous, conflicting or insufficient evidence and request human validation rather than inventing technical explanations or unsupported solutions.

## MVP Boundaries

The MVP will use a controlled Workflow with Retrieval-Augmented Generation (RAG).

The Workflow will coordinate the investigation steps. Deterministic Python components will handle data validation, customer and product-version checks, known-issue matching and SLA lookups where sufficient information is available.

The RAG component will retrieve relevant passages from the supplied technical documentation. An LLM will use the retrieved evidence, together with the structured ticket context, to help prepare an internal recommendation.

An autonomous Agent architecture is not required for this MVP. The system will not independently make support decisions or take actions on behalf of agents.

The system must not present a known-issue match as reliable when the ticket version conflicts with the customer's registered product version. Such cases must be flagged for human verification before version-dependent recommendations are made.

The system may look up SLA response and resolution targets when a matching tier and severity definition exists. It will not claim an SLA breach or calculate remaining time unless the necessary timestamps and business rules are available. Missing SLA definitions must be explicitly flagged rather than estimated.

## Initial Success Criteria

The MVP will be evaluated using the following dimensions:

1. **Known-issue identification:** Does the system identify the expected known issue when sufficient evidence is available?
2. **Version validation:** Does it correctly identify product-version compatibility and inconsistencies?
3. **Documentation retrieval:** Does it retrieve relevant technical documentation and supporting evidence?
4. **Recommendation quality:** Are the suggested investigative steps supported by the available evidence?
5. **Safe abstention:** Does it recognize insufficient or conflicting evidence and request human validation?

### Primary Business Metric

The primary business metric will be the reduction in the time required for a support agent to prepare an initial ticket investigation.

Time saved will be calculated by comparing the manual investigation time with the time required when using the assistant:

Time saved (%) = ((T_manual - T_assistant) / T_manual) × 100

A positive result indicates a reduction in investigation time.

This metric will be assessed alongside quality and safety guardrails, including correct known-issue identification, version consistency, documentation relevance, evidence accuracy and appropriate abstention when information is insufficient or conflicting.

The baseline and assistant-assisted investigation times must be measured on comparable cases. If direct support-agent measurements are unavailable, simulated measurements will be clearly identified as preliminary evidence rather than real-world productivity gains.

The initial evaluation will use the supplied evaluation dataset and additional test cases covering successful, ambiguous and unknown scenarios.

Performance improvements will be assessed against an initial baseline rather than assumed in advance.

### Evaluation Set Extensions

The eight supplied evaluation cases will be extended with two additional cases designed to test important safety and data-consistency requirements:

- **EVAL-009 — Product-version mismatch:** A ticket declares a different product version from the customer's registered version. The expected behaviour is to flag the inconsistency and abstain from version-dependent recommendations until the version is verified.
- **EVAL-010 — Critical security incident:** A critical security-related ticket has no confirmed match in the known-issues dataset. The expected behaviour is to flag the critical nature of the incident, avoid unsupported technical recommendations and request human escalation.

These additional cases will bring the evaluation set to ten cases. Their purpose is to test controlled failure, appropriate abstention and human oversight, not only successful issue identification.

The supplied evaluation dataset does not include product-version information. Version-dependent evaluation must therefore use cases with explicitly defined version information rather than inferred mappings to historical tickets.
