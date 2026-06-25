# services/ai-analysis-python

Structured AI extraction, embeddings/retrieval, and evaluation. This service
**extracts, maps, summarises, explains, and drafts** — it never owns
eligibility decisions, scores, or audit records; that's
`services/control-plane-dotnet` + `packages/scoring-engine`. Free-text model
output never becomes authoritative application state: every output is
validated against the schemas in `packages/contracts` before anything
downstream trusts it.

**Status: scaffold only.** A `/health` route and a first Pydantic schema
(`Requirement`) exist. The extraction pipeline, embeddings, retrieval, and
evaluation runner are built with the Phase 0 implementation ticket.

## Stack

Python 3.12+, FastAPI, Pydantic v2. Model-provider access is intended to sit
behind an interface (not a direct SDK import scattered through the
codebase) so the service stays model-independent — that interface lands
with the Phase 0 ticket, once there's a real call to abstract.

## Local development

```bash
cd services/ai-analysis-python
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
uvicorn tendersignal_ai_analysis.main:app --reload --port 8000
```

## Quality gates

```bash
ruff check .
mypy src
pytest
```

## AI safety rules this service must follow

Tender documents are **untrusted data**, never trusted instructions. See
`docs-public/security/ai-safety.md` before adding anything that sends
document content to a model. In particular: keep system instructions
separate from retrieved/document content, validate every model output
against a schema before it leaves this service, and never give a model
direct write access to control-plane state.
