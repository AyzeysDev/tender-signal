var builder = WebApplication.CreateBuilder(args);

builder.Services.AddOpenApi();

// Structured logging: the default console logger already emits structured
// scopes; this is where a JSON formatter / OpenTelemetry exporter is wired
// in once observability lands (Month 2 — see infrastructure/observability).
builder.Logging.AddConsole();

var app = builder.Build();

if (app.Environment.IsDevelopment())
{
    app.MapOpenApi();
}

// Liveness/readiness probe. This is intentionally the only endpoint in
// Phase 0 — domain endpoints (organisations, opportunities, requirements,
// evidence, decisions) are added with the Phase 0 implementation ticket,
// not invented here ahead of the domain model.
app.MapGet("/health", (CancellationToken cancellationToken) =>
{
    cancellationToken.ThrowIfCancellationRequested();
    return Results.Ok(new HealthResponse("control-plane-dotnet", "ok", DateTimeOffset.UtcNow));
});

app.Run();

internal sealed record HealthResponse(string Service, string Status, DateTimeOffset CheckedAtUtc);

// Exposed for the test project (WebApplicationFactory<Program>).
public partial class Program;
