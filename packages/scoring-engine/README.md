# packages/scoring-engine

A pure, testable .NET library implementing TenderSignal's deterministic
side: mandatory eligibility gates today, and (once Phase 1 lands) the
weighted opportunity-fit scoring formula described in the product spec.
Referenced by `services/control-plane-dotnet`. No I/O, no model calls — by
design, so every rule is independently unit-testable and auditable apart
from any LLM behaviour.

## What's here today

- `EligibilityGateResult` — the four allowed outcomes (`Pass`, `Fail`,
  `Unknown`, `RequiresConfirmation`).
- `IEligibilityRule<TContext>` — the shape every mandatory-gate rule
  follows.
- `ClosingDateEligibilityRule` — one fully implemented example rule (has the
  opportunity's closing date passed?).

## What's deliberately not here yet

Certification-currency, panel-membership, location-support, and
turnover/insurance rules, plus the weighted scoring formula
(`docs/...` capability-alignment / evidence-readiness / etc. dimensions) —
these depend on the domain model (`Organisation`, `Opportunity`,
`Requirement`, `Evidence`) that lands with the Phase 0 implementation
ticket. Adding them before that model exists would mean guessing the
shape twice.

## Testing

```bash
cd packages/scoring-engine
dotnet test
```
