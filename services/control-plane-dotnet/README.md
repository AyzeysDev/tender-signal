# services/control-plane-dotnet

The deterministic core of TenderSignal: organisations, profiles,
opportunities, requirements, evidence, scores, decisions, tasks, audit
history, business rules, permissions, and workflow status. This is where
eligibility gates and scores are *calculated and enforced* — the AI service
(`services/ai-analysis-python`) only extracts and recommends.

**Status: scaffold only.** A single `/health` endpoint exists today, with
nullable reference types, analyzers, and warnings-as-errors enabled so the
project is ready for domain code. The domain model (Organisation, Opportunity,
Requirement, Evidence, Decision, the eligibility-gate evaluator) is built as
part of the Phase 0 implementation ticket — see the root README's roadmap.

## Stack

.NET 10 / ASP.NET Core, C# 14. Modular monolith — see
`docs-public/decisions/` for why this project does not start with multiple
.NET microservices.

## Local development

Requires the .NET 10 SDK.

```bash
cd services/control-plane-dotnet
dotnet restore
dotnet build
dotnet run --project src/TenderSignal.ControlPlane.Api
# in another shell:
curl http://localhost:5080/health
```

## Testing

```bash
cd services/control-plane-dotnet
dotnet test
```

## Conventions

- `Nullable`, `TreatWarningsAsErrors`, and `EnableNETAnalyzers` are set
  repo-wide for this service via `Directory.Build.props` — do not disable
  them in an individual `.csproj` to silence a warning; fix the warning.
- Every public action that mutates state must propagate a
  `CancellationToken` and write an audit record once the audit module
  exists (Phase 0+).
- EF Core + PostgreSQL is the intended persistence stack (see root README);
  it is not wired up yet because there is no domain model to persist.
