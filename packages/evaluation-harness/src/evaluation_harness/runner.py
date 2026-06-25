"""Regression-test entry point.

This is intentionally decoupled from any specific extractor call: it scores
*already-produced* predictions against labelled cases, rather than invoking
services/ai-analysis-python directly. That keeps the harness usable in CI
without a live model call, and makes it trivial to compare two prediction
sets (e.g. before/after a prompt change) against the same ground truth.

Wiring this up to a live extraction run (dump predictions to JSON, then
point --predictions-dir at them) is part of the Phase 0 implementation
ticket and the Month-3 model-comparison workflow.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from evaluation_harness.metrics import RequirementMatchMetrics, score_requirements
from evaluation_harness.schema import EvaluationCase, PredictedRequirement

DEFAULT_CASES_DIR = Path(__file__).resolve().parents[4] / "data" / "evaluation-cases"


def load_case(path: Path) -> EvaluationCase:
    return EvaluationCase.model_validate_json(path.read_text())


def load_predictions(path: Path) -> list[PredictedRequirement]:
    raw = json.loads(path.read_text())
    return [PredictedRequirement.model_validate(item) for item in raw]


def run_case(
    case: EvaluationCase, predicted: list[PredictedRequirement]
) -> RequirementMatchMetrics:
    return score_requirements(case, predicted)


def run_suite(
    cases_dir: Path, predictions_dir: Path | None
) -> dict[str, RequirementMatchMetrics | None]:
    """Returns metrics per case id. A value of None means no predictions
    file was found for that case yet (not a failure — just not evaluated).
    """
    results: dict[str, RequirementMatchMetrics | None] = {}
    for case_path in sorted(cases_dir.glob("*.json")):
        case = load_case(case_path)
        predictions_path = (predictions_dir / f"{case.case_id}.json") if predictions_dir else None
        if predictions_path is not None and predictions_path.exists():
            predicted = load_predictions(predictions_path)
            results[case.case_id] = run_case(case, predicted)
        else:
            results[case.case_id] = None
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the TenderSignal evaluation harness.")
    parser.add_argument("--cases-dir", type=Path, default=DEFAULT_CASES_DIR)
    parser.add_argument("--predictions-dir", type=Path, default=None)
    args = parser.parse_args(argv)

    results = run_suite(args.cases_dir, args.predictions_dir)
    for case_id, metrics in results.items():
        if metrics is None:
            print(f"{case_id}: no predictions found — skipped")
            continue
        print(
            f"{case_id}: precision={metrics.precision:.2f} recall={metrics.recall:.2f} "
            f"mandatory_accuracy={metrics.mandatory_classification_accuracy:.2f} "
            f"citation_correctness={metrics.citation_correctness:.2f}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
