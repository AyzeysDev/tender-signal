from evaluation_harness.metrics import score_requirements
from evaluation_harness.schema import EvaluationCase, PredictedRequirement

CASE = EvaluationCase.model_validate(
    {
        "caseId": "unit-test-case",
        "description": "synthetic",
        "expectedRequirements": [
            {
                "requirementId": "REQ-017",
                "type": "certification",
                "mandatory": True,
                "expectedCitation": {"document": "a.pdf", "page": 14, "clause": "4.2(c)"},
            },
            {
                "requirementId": "REQ-001",
                "type": "deadline",
                "mandatory": False,
                "expectedCitation": {"document": "b.pdf", "page": 1, "clause": "1.1"},
            },
        ],
        "expectedEligibility": [
            {"ruleId": "mandatory.certification.iso27001", "expectedResult": "fail"}
        ],
        "expectedRecommendation": "CONDITIONAL_BID",
    }
)


def test_perfect_prediction_scores_1_0_across_the_board() -> None:
    predicted = [
        PredictedRequirement.model_validate(
            {"requirementId": "REQ-017", "type": "certification", "mandatory": True,
             "citationDocument": "a.pdf", "citationPage": 14, "citationClause": "4.2(c)"}
        ),
        PredictedRequirement.model_validate(
            {"requirementId": "REQ-001", "type": "deadline", "mandatory": False,
             "citationDocument": "b.pdf", "citationPage": 1, "citationClause": "1.1"}
        ),
    ]

    metrics = score_requirements(CASE, predicted)

    assert metrics.precision == 1.0
    assert metrics.recall == 1.0
    assert metrics.mandatory_classification_accuracy == 1.0
    assert metrics.citation_correctness == 1.0


def test_missed_requirement_lowers_recall_but_not_precision() -> None:
    predicted = [
        PredictedRequirement.model_validate(
            {"requirementId": "REQ-017", "type": "certification", "mandatory": True,
             "citationDocument": "a.pdf", "citationPage": 14, "citationClause": "4.2(c)"}
        ),
    ]

    metrics = score_requirements(CASE, predicted)

    assert metrics.precision == 1.0
    assert metrics.recall == 0.5


def test_hallucinated_requirement_lowers_precision_but_not_recall() -> None:
    predicted = [
        PredictedRequirement.model_validate(
            {"requirementId": "REQ-017", "type": "certification", "mandatory": True,
             "citationDocument": "a.pdf", "citationPage": 14, "citationClause": "4.2(c)"}
        ),
        PredictedRequirement.model_validate(
            {"requirementId": "REQ-001", "type": "deadline", "mandatory": False,
             "citationDocument": "b.pdf", "citationPage": 1, "citationClause": "1.1"}
        ),
        PredictedRequirement.model_validate(
            {"requirementId": "REQ-999", "type": "deliverable", "mandatory": False,
             "citationDocument": None, "citationPage": None, "citationClause": None}
        ),
    ]

    metrics = score_requirements(CASE, predicted)

    assert metrics.precision == 2 / 3
    assert metrics.recall == 1.0
