# Keyword Baseline: Threshold Analysis

## 1. Objective

The objective of this experiment was to investigate how the minimum keyword-overlap threshold affects the performance of the diagnostic keyword matcher.

The experiment used the eight cases in `data/evaluation_sets/eval_tickets.csv`.

## 2. Method

The diagnostic function `find_matching_issues_unfiltered()` was evaluated using three minimum keyword-overlap thresholds:

- Threshold 1: at least one matching keyword.
- Threshold 2: at least two matching keywords.
- Threshold 3: at least three matching keywords.

This experiment deliberately ignores product-version compatibility. It is intended for diagnostic comparison, not operational ticket processing.

## 3. Results

| Metric | Threshold 1 | Threshold 2 | Threshold 3 |
|---|---:|---:|---:|
| Exact outcome accuracy | 75.0% | 75.0% | 87.5% |
| Positive Top-1 accuracy | 100.0% | 83.3% | 83.3% |
| Recall@3 | 100.0% | 83.3% | 83.3% |
| Correct abstention rate | 0.0% | 50.0% | 100.0% |

## 4. Interpretation

Threshold 1 retrieves all six expected known issues but produces two false positives.

Threshold 2 correctly abstains on one negative case but misses one expected known issue.

Threshold 3 achieves the highest exact outcome accuracy and correctly abstains on both negative cases. However, it also misses one expected known issue (EVAL-008, KI-002).

This illustrates the trade-off between retrieving relevant issues and avoiding false-positive matches.

## 5. Decision

The operational, version-aware keyword baseline remains unchanged.

The threshold experiment is retained as a diagnostic analysis. Threshold 3 is not adopted as the operational threshold because the evaluation dataset contains only eight cases and the stricter threshold rejects a relevant known issue.

Further evaluation with a larger and more representative dataset would be necessary before selecting a different operational threshold.

## 6. Limitations

- The evaluation dataset contains only eight cases.
- Keyword overlap does not understand semantic similarity.
- The diagnostic matcher does not enforce product-version compatibility.
- Results on this small dataset should not be interpreted as evidence of general performance on future support tickets.
