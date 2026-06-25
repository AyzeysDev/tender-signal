# Contributing to TenderSignal

Thanks for considering a contribution. This project is in its early,
foundation-laying phase (see the root [README.md](README.md) for current
implementation status) — please read this whole document before opening a
pull request, since several rules here exist specifically to keep an
AI-assisted product honest and safe.

## Before you start

- Check open issues/ADRs in `docs-public/decisions/` so you're not
  duplicating in-flight work.
- For anything that changes architecture, scope, or a non-negotiable product
  principle (listed below), open an issue or draft an ADR first — don't
  jump straight to a large PR.

## Non-negotiable principles (do not submit PRs that violate these)

1. **Qualification accelerator, never a win predictor.** No feature, copy, or
   metric may imply a probability of winning a tender. See
   `docs-public/data/austender-data-reality.md`.
2. **Deterministic / probabilistic split.** Eligibility gates, scores,
   permissions, and audit records are deterministic code. The LLM extracts,
   maps, summarises, explains, and drafts — it never becomes authoritative
   state directly.
3. **Every conclusion is cited.** A tender clause, a verified evidence
   record, a historical award record, or an explicitly labelled assumption —
   no unsupported claims in a brief.
4. **Tender documents are untrusted data.** Never let document content be
   interpreted as system instructions. See
   `docs-public/security/ai-safety.md`.
5. **Human approval gate.** No code path lets an AI step submit a tender,
   change credentials, fabricate qualifications, or finalise a bid/no-bid
   decision without a human action.
6. **No AusTender-licence violations.** Keep the CC BY 3.0 AU attribution
   intact wherever AusTender-derived data is displayed or exported.

## Development workflow

- **Branching:** short-lived feature branches off `main`, trunk-based. Avoid
  long-running branches.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/)
  (`feat:`, `fix:`, `chore:`, `docs:`, `test:`, `refactor:`). This drives the
  changelog and makes history scannable.
- **Versioning:** [Semantic Versioning](https://semver.org/) once tagged
  releases begin; pre-1.0, breaking changes are still flagged in
  `CHANGELOG.md`.
- **Pull requests:** use the PR template, keep them scoped to one concern,
  and make sure the relevant CI workflow (web/.NET/Python) passes.
- **Tests:** new logic needs a test in the same PR. Deterministic rules
  (eligibility gates, scoring) need unit tests; AI extraction changes need an
  evaluation-harness case (`packages/evaluation-harness`,
  `data/evaluation-cases/`), not just a manual check.

## Per-runtime expectations

- **`apps/web-nextjs`:** strict TypeScript, ESLint clean, no business rule
  (eligibility, scoring) implemented only in a React component — it must
  call the control plane.
- **`services/control-plane-dotnet`:** nullable reference types on,
  analyzer warnings treated seriously, explicit project boundaries, no
  premature microservice split.
- **`services/ai-analysis-python`:** Pydantic schemas for every model
  input/output, type-checked (mypy), linted (ruff), prompt/model version
  tracked alongside any change that affects extraction behaviour.
- **`services/procurement-ingestion-java`:** not yet implemented (Month 2 —
  see its `README.md`). PRs adding Java code before that milestone will be
  asked to wait or be redirected into the ADR process.

## Documentation discipline

- `docs/` and `plans/` are private working material and are gitignored —
  never add files there expecting them to be published, and never remove
  them from `.gitignore`.
- Public-facing architecture/decision/data/security/evaluation docs belong
  in `docs-public/`.
- If your change affects product principles, data-quality handling, or
  architecture, add or update the relevant `docs-public/` file in the same
  PR.

## Reporting issues

Functional bugs and feature requests: GitHub issues, using the provided
templates. Security vulnerabilities: see [SECURITY.md](SECURITY.md) — do not
file a public issue.
