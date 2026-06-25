# packages/evaluation-harness

The regression safety net for AI extraction and recommendation quality.
Every prompt, model, or retrieval change is expected to re-run this against
the labelled case set before being merged — a new model/prompt is promoted
only on *measured* improvement, never because it "sounds better."

## What this answers

- Did requirement extraction precision/recall change?
- Are mandatory requirements classified correctly?
- Are citations correct (right document/page/clause)?
- Did a change regress a previously-passing case?

## Layout

- `src/evaluation_harness/schema.py` — `EvaluationCase` (labelled ground
  truth) and `PredictedRequirement` (the minimal shape an extractor's
  output needs to be scored).
- `src/evaluation_harness/metrics.py` — pure scoring functions (precision,
  recall, mandatory-classification accuracy, citation correctness).
- `src/evaluation_harness/runner.py` — loads cases from
  `data/evaluation-cases/*.json`, loads a directory of prediction JSON
  files, and prints per-case metrics. Decoupled from any specific extractor
  call so it runs in CI without a live model.

## Status

One sample case (`data/evaluation-cases/case-001-iso27001-blocker.json`)
exists to exercise the pipeline end to end. The full 30–50-case labelled
set described in the evaluation strategy
(`docs-public/evaluation/evaluation-strategy.md`) is built alongside the
Phase 0 implementation ticket, once there's a real extractor to label
against.

## Running it

```bash
cd packages/evaluation-harness
pip install -e ".[dev]"
pytest
# once a real extractor exists and dumps predictions to a directory:
tendersignal-eval --predictions-dir /path/to/predictions
```

## Adding a case

1. Write a synthetic tender excerpt (or point at one in
   `data/synthetic-tenders/`).
2. Hand-label every requirement you'd expect a competent reviewer to
   extract, including the exact citation (document/page/clause).
3. Save as `data/evaluation-cases/case-NNN-<short-name>.json` matching
   `EvaluationCase`'s shape.
4. Add a test asserting the new case loads and, once predictions exist,
   scores as expected.
