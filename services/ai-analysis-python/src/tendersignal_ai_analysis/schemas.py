"""Pydantic mirror of packages/contracts/schemas/*.schema.json.

These are the structured-output types the extraction pipeline will validate
against once it exists (Phase 0 implementation ticket). Keep field names and
constraints in sync with the JSON Schema files — those are the source of
truth across languages, this is the Python-typed view of them.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class RequirementType(StrEnum):
    MANDATORY_ELIGIBILITY = "mandatory-eligibility"
    TECHNICAL_CAPABILITY = "technical-capability"
    PRIOR_EXPERIENCE = "prior-experience"
    CERTIFICATION = "certification"
    INSURANCE = "insurance"
    SECURITY = "security"
    PERSONNEL = "personnel"
    LOCATION = "location"
    TIMEFRAME = "timeframe"
    FINANCIAL = "financial"
    RESPONSE_FORMAT = "response-format"
    CONTRACTUAL_RISK = "contractual-risk"
    EVALUATION_CRITERION = "evaluation-criterion"
    DELIVERABLE = "deliverable"
    DEADLINE = "deadline"
    CLARIFICATION_QUESTION = "clarification-question"


class RequirementEvidenceCitation(BaseModel):
    document: str
    page: int = Field(ge=1)
    clause: str


class Requirement(BaseModel):
    """A structured requirement extracted from a tender document.

    This is model *output*, not authoritative state: a mandatory
    requirement only becomes a PASS/FAIL/UNKNOWN/REQUIRES_CONFIRMATION via
    a deterministic rule in packages/scoring-engine, never via this model's
    own fields.
    """

    requirement_id: str = Field(alias="requirementId", pattern=r"^REQ-\d+$")
    type: RequirementType
    mandatory: bool
    description: str = Field(min_length=1)
    evidence: RequirementEvidenceCitation
    confidence: float = Field(ge=0, le=1)
    requires_human_review: bool = Field(alias="requiresHumanReview")

    model_config = {"populate_by_name": True}
