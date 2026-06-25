# scripts

Small, repo-wide operational scripts that don't belong to a single service.
Per-service scripts (e.g. `dotnet test`, `pytest`, `npm run lint`) stay
documented in that service's own README — this directory is for things
that span the whole repo.

- `check-private-docs.sh` — fails if `docs/` or `plans/` ever become
  tracked by git, or if they're removed from `.gitignore`. Run locally
  before pushing if you've touched `.gitignore`; wired into CI via
  `.github/workflows/`.
