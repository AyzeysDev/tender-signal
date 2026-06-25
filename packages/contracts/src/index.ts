/**
 * Hand-kept TypeScript mirror of ../schemas/*.schema.json. The JSON Schema
 * files are the source of truth (used for runtime validation in Python via
 * Pydantic, and in .NET via System.Text.Json contracts); these types exist
 * so apps/web-nextjs gets compile-time safety without a codegen step that
 * would be overkill at this repository's current size.
 *
 * If you change a field here, change the matching .schema.json file (and
 * vice versa) in the same commit.
 */

export type RequirementType =
  | "mandatory-eligibility"
  | "technical-capability"
  | "prior-experience"
  | "certification"
  | "insurance"
  | "security"
  | "personnel"
  | "location"
  | "timeframe"
  | "financial"
  | "response-format"
  | "contractual-risk"
  | "evaluation-criterion"
  | "deliverable"
  | "deadline"
  | "clarification-question";

export interface RequirementEvidenceCitation {
  document: string;
  page: number;
  clause: string;
}

export interface Requirement {
  requirementId: string;
  type: RequirementType;
  mandatory: boolean;
  description: string;
  evidence: RequirementEvidenceCitation;
  confidence: number;
  requiresHumanReview: boolean;
}

export type EvidenceMatchStatus = "verified" | "self-declared" | "expired" | "missing" | "requires-confirmation";
export type EvidenceMatchStrength = "strong" | "moderate" | "weak" | "gap" | "blocker";

export interface EvidenceMatch {
  requirementId: string;
  matchedCapabilityId: string | null;
  evidenceDocument: string | null;
  status: EvidenceMatchStatus;
  strength: EvidenceMatchStrength;
  freshnessNote: string | null;
  recommendedAction: string | null;
}

export type EligibilityGateResult = "pass" | "fail" | "unknown" | "requires-confirmation";

export interface EligibilityResult {
  ruleId: string;
  requirementId: string;
  result: EligibilityGateResult;
  reason: string | null;
}

export type RecommendationDecision = "BID" | "CONDITIONAL_BID" | "NO_BID" | "DEFER" | "REQUEST_CLARIFICATION" | "ESCALATE";

/**
 * Never name a field "winProbability" or similar — TenderSignal cannot
 * honestly compute one from AusTender/OCDS data. See
 * docs-public/data/austender-data-reality.md.
 */
export interface RecommendationScores {
  capabilityFit: number;
  evidenceReadiness: number;
  commercialFit: number;
  historicalOpportunityFit: number;
  deliveryFeasibility: number;
}

export interface RecommendationBlocker {
  requirementId: string;
  reason: string;
}

export interface RecommendationCitation {
  claim: string;
  source: string;
}

export interface RecommendationBrief {
  recommendation: RecommendationDecision;
  mandatoryGate: EligibilityGateResult;
  scores: RecommendationScores;
  blockers: RecommendationBlocker[];
  assumptions: string[];
  citations: RecommendationCitation[];
}
