# infrastructure/docker

Per-service Dockerfiles. **Status: not yet needed.** Local development runs
each Month-1 service natively (`npm run dev`, `dotnet run`,
`uvicorn ...`) against the Postgres container defined in the root
`docker-compose.yml` — see that file's comments.

Dockerfiles for `apps/web-nextjs`, `services/control-plane-dotnet`, and
`services/ai-analysis-python` are added once there is a reason to run them
in containers locally (e.g. integration testing across services, or
preparing for Month-2 Azure Container Apps deployment) — not preemptively.

`services/procurement-ingestion-java` gets a Dockerfile when it gets a
service, in Month 2.
