# tests

Home for **cross-service** integration/end-to-end tests — e.g. "upload a
tender via the API, confirm a brief comes back citing the right clause" —
once more than one service exists to integrate across.

## Status

Empty. Each service currently tests itself in isolation
(`apps/web-nextjs` via Vitest, `services/control-plane-dotnet` via xUnit,
`services/ai-analysis-python` via pytest); there's no cross-service path to
test yet. The Phase 0 implementation ticket's "one end-to-end test path"
is expected to land here once the qualification pipeline actually spans
services.
