"""Scoring functions. Pure, deterministic, no I/O — kept separate from
runner.py so each metric is independently unit-testable.
"""

from __future__ import annotations

from dataclasses import dataclass

from evaluation_harness.schema import EvaluationCase, PredictedRequirement


@dataclass(frozen=True)
class RequirementMatchMetrics:
    precision: float
    recall: float
    mandatory_classification_accuracy: float
    citation_correctness: float


def score_requirements(
    case: EvaluationCase, predicted: list[PredictedRequirement]
) -> RequirementMatchMetrics:
    expected_ids = {r.requirement_id for r in case.expected_requirements}
    predicted_ids = {p.requirement_id for p in predicted}

    true_positives = expected_ids & predicted_ids

    precision = len(true_positives) / len(predicted_ids) if predicted_ids else 0.0
    recall = len(true_positives) / len(expected_ids) if expected_ids else 0.0

    predicted_by_id = {p.requirement_id: p for p in predicted}
    mandatory_correct = 0
    citation_correct = 0
    for expected in case.expected_requirements:
        match = predicted_by_id.get(expected.requirement_id)
        if match is None:
            continue
        if match.mandatory == expected.mandatory:
            mandatory_correct += 1
        if (
            match.citation_document == expected.expected_citation.document
            and match.citation_page == expected.expected_citation.page
            and match.citation_clause == expected.expected_citation.clause
        ):
            citation_correct += 1

    total_expected = len(case.expected_requirements)
    mandatory_accuracy = mandatory_correct / total_expected if total_expected else 0.0
    citation_accuracy = citation_correct / total_expected if total_expected else 0.0

    return RequirementMatchMetrics(
        precision=precision,
        recall=recall,
        mandatory_classification_accuracy=mandatory_accuracy,
        citation_correctness=citation_accuracy,
    )
