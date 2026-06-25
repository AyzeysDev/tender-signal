# data/seed

Seed data for local development: the hardcoded supplier capability profile
(company data, capability data, evidence with `verified | self-declared |
expired | missing` status) described in Phase 0 of the roadmap.

## Status

Empty. Populated by the Phase 0 implementation ticket. Until then, there is
no domain model in `services/control-plane-dotnet` to seed.

## What will live here

- One supplier capability profile (JSON), with 3–4 evidence items spanning
  each evidence status, including at least one expired certification (the
  ISO 27001 example from the product spec) to exercise the deterministic
  eligibility gate.
- A loader script invoked by `services/control-plane-dotnet` on local
  startup (development environment only — never in a deployed environment).
