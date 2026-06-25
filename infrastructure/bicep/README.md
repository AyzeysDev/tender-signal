# infrastructure/bicep

**Status: not yet implemented. Introduced in Month 2.**

## Why it doesn't exist yet

There is nothing deployable yet — Month 1's job is to prove the
qualification workflow end to end locally. Writing Azure infrastructure-as-
code before a service is container-ready would be infrastructure theatre:
untested Bicep that drifts from reality the moment a real deployment is
attempted.

## What it will own (Month 2)

Azure Container Apps (web, control-plane, ai-analysis, and once it exists,
procurement-ingestion), Azure Database for PostgreSQL (flexible server,
with pgvector), Blob Storage (tender documents, certifications, case
studies), Key Vault, managed identity, Application Insights, and the
GitHub Actions workflows that deploy via this Bicep. Service Bus is added
only once direct in-process calls between Month-1 services stop being
sufficient (see the root README's "Messaging" notes).

Kubernetes is explicitly out of scope for the first credible release — see
the root README's scope-discipline section.
