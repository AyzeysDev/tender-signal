# packages/contracts

Canonical, language-neutral definitions of the objects that cross service
boundaries: `Requirement`, `EvidenceMatch`, `EligibilityResult`,
`RecommendationBrief`. The point of this package is to stop the same shape
from being invented three times (Python extraction output, .NET API
response, Next.js UI props) and drifting.

## Layout

- `schemas/*.schema.json` — JSON Schema (2020-12). **Source of truth.** Used
  for runtime validation (Pydantic models in `services/ai-analysis-python`
  are generated/checked against these; the .NET API documents the same
  shape via OpenAPI).
- `src/index.ts` — hand-kept TypeScript mirror for `apps/web-nextjs`'s
  compile-time safety. Not codegen — at this repo's size, codegen tooling
  would cost more than it saves. Keep schema and types in the same commit.

## Naming rules (non-negotiable — see docs-public/data/austender-data-reality.md)

Use: `historicalOpportunityFit`, `comparableAwards`, `incumbentConcentration`,
`evidenceReadiness`, `qualificationRecommendation`.

Never: `winProbability`, `predictedWinner`, `guaranteedEligibility`,
`successProbability`. AusTender/OCDS has no bidder or losing-bid data, so any
field implying a probability of winning is a false claim, not a UX choice.

## Status

`Requirement`, `EvidenceMatch`, `EligibilityResult`, and `RecommendationBrief`
are defined to match the structured-output examples in the product spec.
They are not yet produced by a running pipeline — that's the Phase 0
implementation ticket — but any extraction/scoring code written from now on
should validate against these schemas rather than inventing a parallel shape.
