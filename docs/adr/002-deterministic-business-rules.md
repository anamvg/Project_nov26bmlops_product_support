# ADR 002: Use Deterministic Python Rules for Business-Critical Decisions

- **Status:** Accepted
- **Date:** 2026-12-14

## Context

The Nexus AI Support Assistant must make or support several decisions that require predictable and reproducible behaviour.

Examples include:

- Checking whether a ticket's product version is consistent with the customer's registered version.
- Determining whether a known issue applies to a product version.
- Applying severity classification and escalation rules.
- Looking up SLA targets based on customer tier and ticket severity.

These decisions affect the reliability and safety of support recommendations.

An LLM can interpret natural language, but its output may vary between requests. Therefore, business-critical rules should not depend solely on LLM-generated reasoning.

## Decision

We will implement business-critical rules using deterministic Python logic.

The following responsibilities belong to Python:

1. Input validation and customer lookup.
2. Product-version consistency checks.
3. Version compatibility filtering for known issues.
4. Severity classification and escalation rules.
5. SLA lookup and handling of missing SLA definitions.

The LLM may explain the results and prepare internal recommendations, but it must not override deterministic decisions.

If information is missing or conflicting, the workflow must report the uncertainty and request human verification instead of inventing a result.

## Alternatives Considered

### LLM-based business-rule decisions

We considered allowing the LLM to decide whether product versions are compatible, classify severity and interpret SLA requirements.

We rejected this approach because the decisions must be reproducible, testable and consistent with explicit business rules.

### Deterministic Python rules

We selected this approach because Python provides explicit conditions and predictable outputs that can be tested independently of the LLM.

## Consequences

### Positive consequences

- Business-critical decisions are reproducible.
- Rules can be tested independently.
- Version conflicts can be detected before version-dependent recommendations are produced.
- SLA and escalation handling can be evaluated against explicit expected outcomes.
- The LLM cannot silently override safety restrictions.

### Trade-offs and limitations

- Business rules must be explicitly implemented and maintained.
- New rules may require code changes and additional tests.
- Deterministic rules cannot resolve every ambiguous natural-language situation.
- Incorrect or incomplete source data can still produce incorrect results.

## Implementation Notes

The keyword baseline in `src/data/keyword_baseline.py` already implements deterministic keyword matching and product-version compatibility checks.

The function `find_matching_issues()` stops version-dependent matching when a product-version mismatch is detected.

The function `find_matching_issues_unfiltered()` is used for diagnostic evaluation and deliberately ignores version compatibility. It must not be used to produce version-dependent recommendations.

Severity, escalation and SLA rules must be implemented and tested as part of the complete workflow.
