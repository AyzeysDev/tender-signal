# data/synthetic-tenders

Author-written synthetic tender documents used for development and
evaluation — never real, commercially sensitive tender material. Each
synthetic tender should be realistic enough to exercise the extraction
pipeline (a request-for-tender style document with ~10 requirements,
including at least one genuine mandatory blocker, per the Phase 0 scope)
without resembling any real agency or supplier.

## Status

Empty. The first synthetic tender is authored as part of the Phase 0
implementation ticket (see root README roadmap), alongside its matching
labelled case in `data/evaluation-cases/`.

## Conventions (apply once files land here)

- Name files descriptively, e.g. `tender-001-cloud-migration-iso27001.md`.
- Keep each synthetic tender's mandatory blocker explicit and intentional —
  it's the thing the deterministic eligibility gate is tested against.
- Never include real ABNs, real company names, or real personal data.
