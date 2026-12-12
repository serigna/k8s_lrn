var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/health", () => Results.Ok(new
{
    status = "ok",
    service = "dotnet-core"
}));

app.MapGet("/context", (string? q) =>
{
    var query = string.IsNullOrWhiteSpace(q) ? "empty" : q;
    return Results.Ok(new
    {
        query,
        chunks = new[]
        {
            new { id = "doc-1", source = "runbook-k3s.md", text = "k3s uses containerd and cgroups v2 to enforce pod memory limits." },
            new { id = "doc-2", source = "slo-policy.md", text = "Target p95 latency for RAG retrieval is under 250ms." }
        }
    });
});

app.Run();
