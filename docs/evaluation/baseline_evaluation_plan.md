# Baseline Evaluation Plan

## 1. Purpose

The keyword baseline provides a deterministic reference against which later retrieval and LLM-based implementations will be compared.

Its primary purpose is to identify potentially relevant known issues from ticket descriptions using keyword overlap and product-version filtering.

## 2. Evaluation Data

The initial evaluation uses the eight cases provided in `data/evaluation_sets/eval_tickets.csv`.

The dataset contains:
- Ticket descriptions
- Expected ticket categories
- Expected known-issue identifiers, where applicable
- Expected response keywords
- Evaluation notes

Two cases have no expected known issue:
- EVAL-002: Documentation question about webhook configuration.
- EVAL-006: Unknown 403 error requiring further investigation.

These are intentional negative/abstention cases.

## 3. Evaluation Metrics

### 3.1 Top-1 Accuracy

Measures whether the highest-ranked candidate matches the expected known issue.

### 3.2 Recall@3

Measures whether the expected known issue appears among the three highest-ranked candidates.

### 3.3 Correct Abstention

Measures whether the system avoids assigning a known issue when no known issue is expected.

### 3.4 Version Safety

Measures whether version-dependent matching is blocked when ticket and customer product versions conflict.

## 4. Important Data Limitation

The supplied evaluation dataset does not include Nexus product versions or customer identifiers.

Therefore, the original eight cases cannot establish version compatibility.

Keyword retrieval performance will initially be evaluated separately from version-aware matching. No product versions will be inferred or silently assigned to the original cases.

Additional controlled cases with explicitly documented product versions will be used to evaluate version filtering and mismatch handling.


### 4.1 Separation of Retrieval Evaluation and Version Filtering

The evaluation script uses `find_matching_issues_unfiltered()` to assess keyword retrieval independently of product-version compatibility. This is necessary because the supplied evaluation cases do not contain product-version metadata.

The operational baseline uses `find_matching_issues()`, which applies product-version filtering and blocks matching when a version mismatch is detected.

These two functions serve different purposes:

- **Unfiltered diagnostic matching:** evaluates keyword retrieval quality on the supplied eight cases.
- **Version-aware operational matching:** enforces version compatibility before known issues can be recommended.

Results from unfiltered diagnostic matching must not be interpreted as operational recommendations. Version safety is validated separately using controlled cases with explicit version information.

## 5. Evaluation Scope

The keyword baseline evaluates known-issue retrieval only.

Ticket classification, documentation retrieval, SLA qualification, response quality and human acceptance will be evaluated separately as those components are implemented.

## 6. Comparison with Future Implementations

The keyword baseline will serve as the reference for later retrieval and LLM-based approaches.

Any claimed improvement must be supported by comparable evaluation cases and must preserve version safety and correct abstention behaviour.
