# Governance

TenderSignal is currently maintained by a single founding maintainer
(BDFL-style governance) while the project is in its early, pre-1.0 phase.
This document describes how decisions are made today and how that is
expected to evolve.

## Current model

- **Maintainer:** has final say on architecture, scope, and merge decisions,
  and is accountable for the principles in this repository (deterministic/
  probabilistic split, AI safety rules, licensing, data-honesty rules — see
  the root [README.md](README.md) and `docs-public/decisions/`).
- **Contributors:** anyone may open issues or pull requests. Significant
  architectural changes should be proposed as an Architecture Decision
  Record (`docs-public/decisions/`) before implementation.
- **Scope changes:** any change that would violate the non-negotiable
  product principles (no win-probability claims, no AI-authoritative state
  changes, human approval required for bid decisions, AusTender attribution
  retained) requires explicit maintainer sign-off and a recorded ADR.

## How this will change

As the contributor base grows, this document will be updated to introduce:

- a lightweight maintainer/reviewer role for sub-areas (e.g. `apps/web-nextjs`,
  `services/control-plane-dotnet`),
- a documented promotion path for regular contributors,
- a public roadmap review cadence.

There is no commercial entity behind this project today. If that changes,
this document and the licence terms for new contributions will be updated
transparently, not retroactively applied to existing contributions.
