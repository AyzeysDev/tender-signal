import pytest
from pydantic import ValidationError

from tendersignal_ai_analysis.schemas import Requirement


def test_requirement_accepts_valid_payload() -> None:
    requirement = Requirement.model_validate(
        {
            "requirementId": "REQ-017",
            "type": "certification",
            "mandatory": True,
            "description": "Tenderer must hold current ISO 27001 certification",
            "evidence": {
                "document": "conditions-of-participation.pdf",
                "page": 14,
                "clause": "4.2(c)",
            },
            "confidence": 0.98,
            "requiresHumanReview": False,
        }
    )

    assert requirement.requirement_id == "REQ-017"
    assert requirement.mandatory is True


def test_requirement_rejects_out_of_range_confidence() -> None:
    with pytest.raises(ValidationError):
        Requirement.model_validate(
            {
                "requirementId": "REQ-001",
                "type": "deadline",
                "mandatory": False,
                "description": "Response due within 18 days",
                "evidence": {"document": "rft.pdf", "page": 1, "clause": "1.1"},
                "confidence": 1.5,
                "requiresHumanReview": False,
            }
        )
