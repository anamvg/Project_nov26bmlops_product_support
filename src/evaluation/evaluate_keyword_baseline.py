import json
from pathlib import Path

import pandas as pd

from data.keyword_baseline import find_matching_issues_unfiltered

PROJECT_ROOT = Path(__file__).resolve().parents[2]

EVALUATION_FILE = (
    PROJECT_ROOT
    / "data"
    / "evaluation_sets"
    / "eval_tickets.csv"
)

RESULTS_DIR = PROJECT_ROOT / "reports" / "evaluation"

def load_evaluation_data() -> pd.DataFrame:
    """
    Load the evaluation tickets from the CSV file.
    """

    return pd.read_csv(EVALUATION_FILE)

def evaluate_keyword_baseline(
    min_score: int = 1,
) -> pd.DataFrame:
#def evaluate_keyword_baseline() -> pd.DataFrame:
    """
    Evaluate keyword matching on the supplied evaluation tickets.
    """

    evaluation_data = load_evaluation_data()

    results = []

    for _, row in evaluation_data.iterrows():
        candidates = find_matching_issues_unfiltered(
            row["ticket_description"],
            min_score=min_score,
        )
        #candidates = find_matching_issues_unfiltered(
        #    row["ticket_description"]
        #)

        expected_issue = row["expected_known_issue"]

        top_match = (
            candidates[0]["issue_id"] if candidates else None
        )

        if pd.isna(expected_issue):
            top1_correct = top_match is None
            recall_at_3 = None
            correct_abstention = top_match is None

        else:
            top1_correct = top_match == expected_issue

            candidate_ids = [
                candidate["issue_id"]
                for candidate in candidates[:3]
            ]

            recall_at_3 = expected_issue in candidate_ids
            correct_abstention = None

        results.append({
            "eval_id": row["eval_id"],
            "expected_known_issue": expected_issue,
            "top_match": top_match,
            "top1_correct": top1_correct,
            "recall_at_3": recall_at_3,
            "correct_abstention": correct_abstention,
        })

    return pd.DataFrame(results)
def summarize_evaluation(results: pd.DataFrame) -> dict:
    """
    Calculate summary metrics for the keyword baseline.
    """

    positive_cases = results["expected_known_issue"].notna()
    negative_cases = ~positive_cases

    return {
        "total_cases": len(results),
        "exact_outcome_accuracy": results["top1_correct"].mean(),
        "positive_case_top1_accuracy": (
            results.loc[positive_cases, "top1_correct"].mean()
        ),
        "recall_at_3": (
            results.loc[positive_cases, "recall_at_3"].mean()
        ),
        "correct_abstention_rate": (
            results.loc[negative_cases, "correct_abstention"].mean()
        ),
    }
def save_evaluation_results(
    results: pd.DataFrame,
    summary: dict,
) -> None:
    """
    Save detailed evaluation results and summary metrics.
    """

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Save the results for individual evaluation cases.
    results.to_csv(
        RESULTS_DIR / "keyword_baseline_results.csv",
        index=False,
    )

    # Save the summary metrics.
    with open(
        RESULTS_DIR / "keyword_baseline_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)
if __name__ == "__main__":

    results = evaluate_keyword_baseline()

    summary = summarize_evaluation(results)

    save_evaluation_results(results, summary)

    print("\nEVALUATION RESULTS")
    print(results.to_string(index=False))

    print("\nSUMMARY METRICS")

    for metric, value in summary.items():
        print(f"{metric}: {value}")
