# infrastructure/observability

**Status: not yet implemented. Introduced in Month 2.**

## Why it doesn't exist yet

There's no multi-service request path to trace yet — each Month-1 service
exposes only a `/health` endpoint. An OpenTelemetry Collector wired up to
nothing but health checks would prove nothing.

## What it will own (Month 2)

An OpenTelemetry Collector configuration plus per-service instrumentation
so one analysis can be traced end to end: file upload → document
extraction → evidence retrieval → scoring → historical-AusTender query →
model call → human approval. Cost and latency are tracked per tender, per
model call, and per page processed (see the root README's "Cost" and
"Observability" sections), exported to Azure Application Insights.

The local Docker Compose stack gains an `otel-collector` service at the
same time the first cross-service trace exists to capture — not before.
