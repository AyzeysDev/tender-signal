## What does this change

## Why

## Component(s) touched

- [ ] apps/web-nextjs
- [ ] services/control-plane-dotnet
- [ ] services/ai-analysis-python
- [ ] packages/scoring-engine
- [ ] packages/contracts
- [ ] packages/evaluation-harness
- [ ] docs-public / ADR
- [ ] other (infra, scripts, CI)

## Checklist

- [ ] Tests added/updated for new logic (see CONTRIBUTING.md per-runtime
      expectations)
- [ ] If this changes extraction/recommendation behaviour, an evaluation
      case was added/updated (`packages/evaluation-harness`,
      `data/evaluation-cases/`)
- [ ] No business rule (eligibility/scoring) added only inside a UI
      component
- [ ] No claim of win probability / guaranteed eligibility introduced
      (see `docs-public/data/austender-data-reality.md`)
- [ ] No secrets, real tender documents, or real company data committed
- [ ] `docs-public/` updated if this changes architecture, data handling,
      or a product principle
