# services/procurement-ingestion-java

**Status: not yet implemented. Introduced in Month 2.** This directory is a
documented placeholder, not a stub service — there is deliberately no
Spring Boot project here yet.

## Why it doesn't exist in Phase 0 / Month 1

The architecture is intentionally **sequenced** (see
`docs-public/decisions/ADR-001-sequence-runtimes.md`): Month 1 proves the
end-to-end qualification path in .NET + Python + Next.js, using a simple
loader for one year of AusTender data. Standing up a fourth runtime and a
Spring Batch pipeline before that spine exists would add context-switching
and delivery risk without proving anything Month 1 doesn't already need.
The dataset itself doesn't justify urgency either — see
`docs-public/data/austender-data-reality.md`: ~251MB of JSON, not a
high-volume ingestion problem. Java's value here is **resilience and
correctness under the dataset's quirks**, not scale.

## What it will own (Month 2)

- Full OCDS bulk-download backfill (Apr 2007–Jun 2026) and incremental
  monthly updates via the AusTender OCDS API (coverage from 2013).
- Schema validation against OCDS 1.1 compiled releases.
- **Idempotent upserts** keyed on OCID + amendment version — reprocessing a
  release must never create duplicate contracts.
- Handling of the documented data quirks: buyer resolution via
  `parties.roles` (not the empty `buyer` field), identifiers in
  `additionalIdentifiers`, amendment-item de-duplication, cancelled-amendment
  status overwrites, and the amendment chain referencing the *original*
  contract rather than the prior one.
- **Supplier entity resolution v1**: normalised legal name + suffix/
  punctuation stripping + ABN match + a manual-merge queue with a
  confidence threshold. No silent merges.
- Checkpointing and retries (Resilience4j), Actuator/Micrometer metrics, and
  a data-quality report surfacing the quirks above with provenance/
  confidence — not treating every OCDS field as perfect.

## Planned stack

Java + Spring Boot + Spring Batch, Spring WebClient, Bean Validation,
Resilience4j, Testcontainers, Actuator, Micrometer/OpenTelemetry.

## What does ingestion in the meantime?

Month 1's comparable-contract search runs against one year of AusTender
data loaded by a simple .NET/Python loader (see the Phase 1 vertical slice
in the root README's roadmap) — correctness-focused, not the resilient
incremental pipeline this service will become.
