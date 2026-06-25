"""Schema for labelled evaluation cases.

A case is a synthetic tender package plus a human-labelled "ground truth":
the requirements a competent reviewer would extract, whether each is
mandatory, what it should cite, and what the mandatory-eligibility result
should be. Case files live in data/evaluation-cases/*.json.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class ExpectedCitation(BaseModel):
    document: str
    page: int = Field(ge=1)
    clause: str


class ExpectedRequirement(BaseModel):
    requirement_id: str = Field(alias="requirementId")
    type: str
    mandatory: bool
    expected_citation: ExpectedCitation = Field(alias="expectedCitation")

    model_config = {"populate_by_name": True}


class ExpectedEligibility(BaseModel):
    rule_id: str = Field(alias="ruleId")
    expected_result: str = Field(alias="expectedResult")

    model_config = {"populate_by_name": True}


class EvaluationCase(BaseModel):
    case_id: str = Field(alias="caseId")
    description: str
    expected_requirements: list[ExpectedRequirement] = Field(alias="expectedRequirements")
    expected_eligibility: list[ExpectedEligibility] = Field(alias="expectedEligibility")
    expected_recommendation: str = Field(alias="expectedRecommendation")

    model_config = {"populate_by_name": True}


class PredictedRequirement(BaseModel):
    """The minimal shape a real extractor's output must have to be scored.

    Deliberately narrower than packages/contracts' full Requirement model —
    the harness only needs enough to compute precision/recall/citation
    correctness, and shouldn't depend on a specific service's package.
    """

    requirement_id: str = Field(alias="requirementId")
    type: str
    mandatory: bool
    citation_document: str | None = Field(default=None, alias="citationDocument")
    citation_page: int | None = Field(default=None, alias="citationPage")
    citation_clause: str | None = Field(default=None, alias="citationClause")

    model_config = {"populate_by_name": True}
