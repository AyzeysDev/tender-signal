# TenderSignal

**A human-governed AI qualification accelerator for Australian government suppliers.**

TenderSignal turns an uploaded tender, a supplier's verified capability
profile, and historical AusTender award data into a cited, human-approved
bid/no-bid brief — in minutes instead of hours of first-pass manual review.
It is a **qualification accelerator, not a win predictor**, and that
distinction is enforced in the data model, not just the marketing copy.

> **Status:** pre-Phase-0. This repository currently contains the project
> foundation — structure, tooling, licensing, CI, and minimal runtime
> skeletons — not the working qualification pipeline. See
> [Current implementation status](#current-implementation-status) below
> for exactly what exists today.

---

## Executive summary

Australian SMEs bidding for federal technology and professional-services
contracts spend hours per opportunity just deciding whether to bid at all:
reading tender documents, hunting for disqualifying mandatory requirements,
checking whether certifications are still current, estimating delivery
effort, and researching the buying agency's history — before any commercial
judgment about *worth bidding* even starts. TenderSignal automates the
*qualification* step: extract requirements, apply deterministic eligibility
rules, match company evidence, compare against historical AusTender awards,
and produce a transparent, cited recommendation for a human to approve or
override.

## The business problem

The scarce resource for a bidding SME isn't opportunities — it's
**qualified bid capacity**. Every hour spent qualifying a tender that turns
out to have a disqualifying mandatory requirement (an expired
certification, an unsupported delivery location, a missing panel
membership) is an hour not spent on a tender the company can actually win.
TenderSignal optimises for faster rejection of bad fits, earlier detection
of mandatory gaps, and more consistent bid/no-bid decisions — not for
surfacing more opportunities.

## The honest product promise

**Qualification accelerator. Not a win predictor.**

AusTender's public OCDS dataset contains award records, but no tenderer
data, no losing-bid data, no bid-price distributions, and no document
attachments (see [Data provenance](#data-provenance-and-austender-attribution)
below). That means TenderSignal can never honestly compute a probability of
winning — and it never claims to. What it computes instead is a defensible
**Historical Opportunity-Fit & Market-Precedent score**: have agencies
bought comparable services before, at what awarded values, from which
suppliers, with how much incumbent concentration.

TenderSignal does **not** promise: that a company will win; legal
interpretation of procurement rules; guaranteed eligibility; automatic
submission; fabricated tender responses; or replacement of commercial
judgment. A human makes the final bid/no-bid call, every time.

## Target customer and personas

**Initial customer:** an Australian SME (≈10–200 employees) bidding for
federal government technology, consulting, digital, engineering, or
professional-services work.

**Likely users:** Managing Director, Business Development Manager, Bid
Manager, Sales Director, Delivery Lead, Technical Director, Compliance
Manager.

## Current manual workflow and pain points

A typical qualification pass today: search opportunity portals → download
tender documents and attachments → read hundreds of pages → extract
mandatory conditions → search internal drives for evidence → check
certification currency → estimate delivery effort → research the agency and
historical awards → debate whether to bid → build a response plan → and
sometimes discover a disqualifying requirement late, after most of that
effort is sunk. The process is fragmented across portals, PDFs,
spreadsheets, shared drives, CRM systems, email, and human memory.

## What TenderSignal does

Extracts structured requirements from an uploaded tender; applies
deterministic eligibility rules before any AI-derived score is shown;
matches each requirement against a supplier's verified capability evidence;
finds comparable historical AusTender awards; produces a capability-fit
score, a historical-precedent summary, missing-evidence and accreditation
gaps, delivery/commercial risks, clarification questions, and a
response-effort estimate — all cited back to a tender clause, a verified
evidence record, a historical award, or an explicitly labelled assumption.
A human accepts, overrides, or defers the recommendation; that decision
becomes evaluation data.

## What TenderSignal deliberately does not do

No win-probability modelling, no automatic tender scraping, no AI-written
proposal text, no automatic submission, no email sending to agencies, no
CRM integration, no real billing/payments, no mobile app, no
multi-jurisdiction coverage, no Kubernetes, no multi-agent swarm
architecture. See [Known limitations](#known-limitations) and
[`docs-public/roadmap/roadmap.md`](docs-public/roadmap/roadmap.md) for the
full scope-discipline list.

## High-level end-to-end workflow

```
Supplier capability profile ─┐
                              │
Uploaded tender documents ───┼──► Requirement extraction (AI, structured)
                              │           │
Historical AusTender/OCDS ───┘           ▼
        │                    Deterministic eligibility gate (code)
        ▼                                │
Comparable-award search                  ▼
        │                    Evidence matching (AI-assisted, code-verified)
        ▼                                │
        └──────────────► Recommendation brief (structured, cited) ──► Human decision
```

See [`docs-public/architecture/overview.md`](docs-public/architecture/overview.md)
for the full container view.

## Deterministic vs. probabilistic responsibilities

This split is the spine of the product and is non-negotiable:

| | Owns | Never does |
|---|---|---|
| **AI** (`services/ai-analysis-python`) | Extraction, summarisation, explanation, semantic matching, drafting | Decide eligibility, write audit records, finalise a score, submit anything |
| **Deterministic code** (`services/control-plane-dotnet`, `packages/scoring-engine`) | Eligibility gates, score calculation, permissions, workflow state, audit | Trust unvalidated model output, interpret document content as instructions |

A failed mandatory requirement is a hard gate evaluated in code — never a
number an AI can soften.

## Architecture overview

Cross-language by design, each runtime chosen for a genuine responsibility:

- **`apps/web-nextjs`** — operator console (Next.js, React, TypeScript).
- **`services/control-plane-dotnet`** — domain model, workflow, audit,
  permissions (.NET 10, ASP.NET Core, C# 14).
- **`services/ai-analysis-python`** — structured extraction, embeddings,
  retrieval, evaluation (Python, FastAPI, Pydantic).
- **`services/procurement-ingestion-java`** — resilient, incremental OCDS
  ingestion and entity resolution (Java, Spring Boot — **Month 2**).
- **PostgreSQL + pgvector** — operational store and semantic retrieval.

Full detail: [`docs-public/architecture/overview.md`](docs-public/architecture/overview.md).

## Runtime sequencing

The four-runtime architecture is real, but it is **sequenced**, not
launched all at once — see
[ADR-001](docs-public/decisions/ADR-001-sequence-runtimes.md) for the full
reasoning.

| Phase | Runtimes / additions |
|---|---|
| **Month 1** | `.NET 10` + `Python` + `Next.js`. Historical AusTender comparison runs against one year of data via a simple loader. |
| **Month 2** | `+ Java/Spring Boot` ingestion (incremental, idempotent, entity-resolving); Entra ID auth and org isolation; Azure Service Bus where direct calls stop being enough; OpenTelemetry; Azure deployment. |
| **Month 3** | Configurable scoring; outcome-feedback loop; incumbency/concentration graph; prompt-injection test suite; model comparison gated by the evaluation harness; reusable component extraction. |

## Current implementation status

| Component | Status | Note |
|---|---|---|
| Repository foundation (structure, licensing, CI, docs) | **Implemented** | This commit. |
| `apps/web-nextjs` | **In progress** | Scaffold only — strict TS, ESLint, Vitest wired up; a status page; no domain UI. |
| `services/control-plane-dotnet` | **In progress** | Scaffold only — `/health` endpoint, nullable + analyzers + warnings-as-errors enabled; no domain model. |
| `services/ai-analysis-python` | **In progress** | Scaffold only — `/health` endpoint, one Pydantic schema (`Requirement`); no extraction pipeline. |
| `packages/contracts` | **In progress** | JSON Schemas + TS types for the four core objects defined; not yet produced by a running pipeline. |
| `packages/scoring-engine` | **In progress** | Eligibility-gate types + one fully implemented example rule (closing-date check); other rules pending the domain model. |
| `packages/evaluation-harness` | **In progress** | Schema, metrics, runner, and one sample case; full 30–50-case labelled set is Phase 0+. |
| `services/procurement-ingestion-java` | **Planned** | Documented placeholder only — see its README. Month 2. |
| Multi-tenancy, Entra ID auth | **Deferred** | Month 2. |
| Azure deployment, OpenTelemetry | **Deferred** | Month 2. |
| Outcome-feedback loop, model comparison | **Deferred** | Month 3. |

## Phase 0 thin-slice scope

The next implementation milestone, deliberately small: one hardcoded
supplier capability profile, one synthetic tender document, structured
requirement extraction (Pydantic-validated), one deterministic eligibility
gate, one cited brief, one small evaluation set, one end-to-end test path.
No auth, no multi-tenancy, no Java. See
[`docs-public/roadmap/roadmap.md`](docs-public/roadmap/roadmap.md) for the
full phase breakdown and explicit out-of-scope list.

## Future roadmap

See [`docs-public/roadmap/roadmap.md`](docs-public/roadmap/roadmap.md).

## Local development

Prerequisites: Node.js ≥20, .NET 10 SDK, Python ≥3.12, Docker (for
Postgres).

```bash
# 1. Database
cp .env.example .env   # fill in real local values
docker compose up -d postgres

# 2. Web (apps/web-nextjs)
npm install
npm run dev --workspace apps/web-nextjs

# 3. Control plane (services/control-plane-dotnet)
cd services/control-plane-dotnet
dotnet restore && dotnet run --project src/TenderSignal.ControlPlane.Api

# 4. AI analysis service (services/ai-analysis-python)
cd services/ai-analysis-python
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
uvicorn tendersignal_ai_analysis.main:app --reload --port 8000
```

Each service's own README has more detail.

## Repository structure

```
/apps/web-nextjs                      # Operator console (Next.js/TS)
/services
  /control-plane-dotnet               # Domain, workflow, audit (.NET 10)
  /ai-analysis-python                 # Extraction, evaluation (Python)
  /procurement-ingestion-java         # Placeholder — Month 2 (Java/Spring)
/packages
  /contracts                          # Shared JSON Schema + TS types
  /scoring-engine                     # Deterministic eligibility/scoring (.NET)
  /evaluation-harness                 # Regression harness (Python)
  /shared-config                      # Cross-service env-var contract (docs)
/data
  /synthetic-tenders                  # Author-written synthetic tenders
  /evaluation-cases                   # Labelled cases for the harness
  /seed                                # Local-dev seed data
/infrastructure
  /docker                             # Per-service Dockerfiles (none yet)
  /bicep                              # Azure IaC — Month 2
  /observability                      # OpenTelemetry config — Month 2
/docs-public
  /architecture /decisions /data /evaluation /security /roadmap
/scripts                              # Repo-wide operational scripts
/tests                                # Cross-service e2e tests (none yet)
/.github                              # CI workflows, issue/PR templates
docker-compose.yml                    # Local Postgres+pgvector
```

`docs/` and `plans/` are private working material, gitignored, and never
published — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Testing and evaluation approach

Unit tests per service (Vitest, xUnit, pytest) plus a dedicated regression
harness (`packages/evaluation-harness`) for AI extraction/recommendation
quality — precision/recall, mandatory-classification accuracy, citation
correctness, unsupported-claim rate. A prompt/model change is promoted only
on measured improvement against the labelled case set, never because it
"sounds better." Full strategy:
[`docs-public/evaluation/evaluation-strategy.md`](docs-public/evaluation/evaluation-strategy.md).

## AI safety principles

Tender documents are **untrusted data**, never trusted instructions.
Structured output only — free text never becomes authoritative state. The
AI may draft and recommend; it must never submit a tender, alter
credentials, fabricate qualifications, approve a bid, or change historical
records. Full detail:
[`docs-public/security/ai-safety.md`](docs-public/security/ai-safety.md).

## Data provenance and AusTender attribution

Historical procurement data is sourced from the Australian Department of
Finance via AusTender / the Open Contracting Data Standard. The registry
contains ~852,000 contracting processes but **zero** tenderer, tender-item,
document, or bid-price records — so TenderSignal can only ever compute
awarded-value market precedent, never a win probability. Full detail,
including the specific OCDS data quirks the ingestion pipeline must handle:
[`docs-public/data/austender-data-reality.md`](docs-public/data/austender-data-reality.md).

> AusTender data © Commonwealth of Australia, Department of Finance, used
> under the [Creative Commons Attribution 3.0 Australia licence](https://creativecommons.org/licenses/by/3.0/au/)
> (CC BY 3.0 AU). This does not imply Commonwealth endorsement of
> TenderSignal. See [`NOTICE`](NOTICE) for the full attribution and
> disclaimer text.

## Licensing

TenderSignal's source code is licensed under the **[Apache License 2.0](LICENSE)**.

**Why Apache 2.0:** it permits commercial use (keeping a future product
path open), includes an explicit patent grant (relevant once this touches
procurement-adjacent IP), and is well understood by enterprise legal teams
reviewing an open-source dependency — all without restricting the
collaborative/portfolio use this repository serves today.

This licence covers the TenderSignal **codebase only**. It does not
relicense the AusTender/OCDS dataset (which remains under CC BY 3.0 AU), or
any tender document, certification, or evidence a user uploads (which
remains that user's property and responsibility). Recommendation outputs
are decision-support artefacts, not legal, procurement, or compliance
advice — see [`NOTICE`](NOTICE).

## Contribution guidance

See [`CONTRIBUTING.md`](CONTRIBUTING.md) — in particular the non-negotiable
product principles section before proposing anything that touches
eligibility logic, AI safety, or scoring. [`GOVERNANCE.md`](GOVERNANCE.md)
describes current (single-maintainer) decision-making.

## Security reporting

Do not open a public issue for a vulnerability — see
[`SECURITY.md`](SECURITY.md) for private reporting instructions.

## Known limitations

- No working qualification pipeline exists yet — this commit is the
  repository foundation (see [Current implementation status](#current-implementation-status)).
- AusTender/OCDS data cannot support win-probability, bid-price, or
  losing-bidder analytics, by construction — see
  [`docs-public/data/austender-data-reality.md`](docs-public/data/austender-data-reality.md).
- `services/procurement-ingestion-java` does not exist yet; Month-1
  historical-data loading is a deliberately throwaway-quality shortcut.
- No authentication or multi-tenancy exists yet — do not point this at
  real, sensitive company data before Month 2.
- This project is not legally, procurement, or compliance certified.

## Portfolio / interview summary

TenderSignal is a cross-language platform (Spring Boot for OCDS ingestion,
.NET for the control plane and workflow, Python for structured AI
extraction and evaluation, Next.js for the operator console, PostgreSQL +
pgvector for operational and semantic retrieval) built around one
deliberate architectural decision: separate probabilistic extraction/
explanation from deterministic eligibility/scoring, so every recommendation
is evidence-backed, human-approved, evaluated, and observable. It was
approached as a deployment, not a chatbot — a defined customer workflow,
a deliberately narrow first release, real (if quirky) federal procurement
data, and a regression harness from day one rather than "ship and eyeball
it."
