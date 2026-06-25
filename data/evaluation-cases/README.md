# data/evaluation-cases

Labelled ground-truth cases consumed by `packages/evaluation-harness`. See
that package's README for the schema and how to add a case.

`case-001-iso27001-blocker.json` is a minimal case used to exercise the
harness pipeline end to end (loading, scoring, graceful "no predictions
yet" handling). It is not a full realistic tender — the 30–50-case labelled
set described in `docs-public/evaluation/evaluation-strategy.md` is built
alongside the Phase 0 implementation ticket.
