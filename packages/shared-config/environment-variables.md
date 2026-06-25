# Environment variable contract

Canonical list. Update this table and `.env.example` (repo root) together.

| Variable | Used by | Required | Validation |
|---|---|---|---|
| `POSTGRES_HOST` | docker-compose, control-plane | yes (local) | non-empty |
| `POSTGRES_PORT` | docker-compose, control-plane | yes (local) | integer, default `5432` |
| `POSTGRES_DB` | docker-compose, control-plane | yes (local) | non-empty, default `tendersignal` |
| `POSTGRES_USER` | docker-compose, control-plane | yes (local) | non-empty |
| `POSTGRES_PASSWORD` | docker-compose, control-plane | yes (local) | non-empty; real value never committed |
| `CONTROL_PLANE_CONNECTION_STRING` | control-plane-dotnet | yes once persistence is wired up | valid Npgsql connection string |
| `CONTROL_PLANE_PORT` | control-plane-dotnet | no | integer, default `5080` |
| `AI_ANALYSIS_PORT` | ai-analysis-python | no | integer, default `8000` |
| `AI_MODEL_PROVIDER` | ai-analysis-python | yes once model calls exist | one of the supported provider identifiers (service stays model-independent — see its README) |
| `AI_MODEL_NAME` | ai-analysis-python | yes once model calls exist | non-empty |
| `AI_MODEL_API_KEY` | ai-analysis-python | yes once model calls exist | non-empty; real value never committed; production reads from Azure Key Vault (Month 2), not `.env` |
| `NEXT_PUBLIC_CONTROL_PLANE_URL` | web-nextjs | yes | valid URL, default `http://localhost:5080` |

## Month 2 additions (not yet in `.env.example`)

Entra ID tenant/client identifiers, Azure Service Bus connection string,
Azure Key Vault URI, OpenTelemetry exporter endpoint, and
`procurement-ingestion-java`'s own datasource/batch-job configuration. These
are added to this table and `.env.example` when the corresponding service
lands — not speculatively now.
