using Backend.Data;
using Backend.Services;
using Backend.Services.Taxonomy;
using Backend.Services.Verification;
using Backend.Services.Verification.Pipeline;
using Microsoft.EntityFrameworkCore;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

// Configure Neon PostgreSQL Database
var connectionString = DatabaseConfiguration.ResolveConnectionString(builder.Configuration);
if (!string.IsNullOrEmpty(connectionString))
{
    builder.Services.AddDbContext<AppDbContext>(options =>
    {
        options.UseNpgsql(connectionString);
    });
}
else
{
    // Fallback in-memory or empty context registration if connection string is missing
    builder.Services.AddDbContext<AppDbContext>(options =>
    {
        options.UseNpgsql("Host=localhost;Database=neondb;Username=postgres;Password=postgres");
    });
}

// Add CORS
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowAll", policy =>
    {
        policy.AllowAnyOrigin()
              .AllowAnyMethod()
              .AllowAnyHeader();
    });
});

// Register AI Service. The per-request timeout comes from Llm:TimeoutSeconds and is
// enforced by AiService itself, so HttpClient's own 100 s default is disabled.
builder.Services.Configure<LlmClientOptions>(builder.Configuration.GetSection(LlmClientOptions.SectionName));
builder.Services.AddHttpClient<AiService>(client => client.Timeout = Timeout.InfiniteTimeSpan);
builder.Services.AddTransient<ILlmClient>(sp => sp.GetRequiredService<AiService>());
// Python Verification Tool Health & Startup Validation
builder.Services.AddSingleton<PythonToolHealthService>();
builder.Services.AddHostedService<PythonToolStartupValidator>();

builder.Services.AddSingleton<IVerificationPipeline, VerificationPipeline>();
builder.Services.AddSingleton<VerificationService>();
builder.Services.AddSingleton<IIndependentChecksService, IndependentChecksService>();
builder.Services.AddSingleton<WebStrictGatesService>();
builder.Services.AddScoped<OptimizationService>();

// Docker Sandbox, Locked Test Store, Test Generation, and Benchmark Services
builder.Services.AddSingleton<IDockerSandbox, DockerSandbox>();
builder.Services.AddSingleton<ILockedTestStore, LockedTestStore>();
builder.Services.AddTransient<ITestGenerationService, TestGenerationService>();
builder.Services.AddSingleton<IBenchmarkDatasetService, BenchmarkDatasetService>();

// Shared Taxonomy_Definition (Taxonomy:DefinitionPath, default shared/taxonomy.v1.json
// under the app base directory). Loaded on first resolution; an invalid file throws
// TaxonomyLoadException.
builder.Services.AddSingleton<ITaxonomyProvider>(sp =>
    TaxonomyProvider.LoadOrThrow(sp.GetRequiredService<IConfiguration>()));

// Keep-alive service to prevent Render from idling
builder.Services.AddHttpClient("KeepAliveClient");
builder.Services.AddHostedService<KeepAliveService>();

var app = builder.Build();

// Automatically ensure PostgreSQL tables exist when connection string is present
if (!string.IsNullOrEmpty(connectionString))
{
    using (var scope = app.Services.CreateScope())
    {
        try
        {
            var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();
            await db.Database.EnsureCreatedAsync();

            try
            {
                await db.Database.ExecuteSqlRawAsync(@"
                    ALTER TABLE users ADD COLUMN IF NOT EXISTS ""LlmProvider"" character varying(50);
                    ALTER TABLE users ADD COLUMN IF NOT EXISTS ""LlmApiKey"" character varying(500);
                    ALTER TABLE users ADD COLUMN IF NOT EXISTS ""LlmModel"" character varying(100);
                    ALTER TABLE users ADD COLUMN IF NOT EXISTS ""ApiSettingsJson"" text;
                    ALTER TABLE audit_generations ADD COLUMN IF NOT EXISTS ""PipelineStateJson"" text NOT NULL DEFAULT '{}';
                    ALTER TABLE audit_generations ADD COLUMN IF NOT EXISTS ""PipelineStage"" character varying(30) NOT NULL DEFAULT 'prompt';
                ");
            }
            catch (Exception schemaEx)
            {
                app.Logger.LogWarning(schemaEx, "Schema migration check for API settings columns encountered an issue.");
            }

            app.Logger.LogInformation("Neon PostgreSQL database initialized successfully.");
        }
        catch (Exception ex)
        {
            app.Logger.LogWarning(ex, "Could not initialize PostgreSQL database at startup.");
        }
    }
}

// Enable Swagger in all environments so you can test endpoints from your browser
app.UseSwagger();
app.UseSwaggerUI(c =>
{
    c.SwaggerEndpoint("/swagger/v1/swagger.json", "MACI Backend API v1");
    c.RoutePrefix = "swagger";
});

// Only enable HTTPS redirection if explicitly configured (Render and local dev use HTTP upstream)
if (app.Configuration.GetValue<bool>("EnableHttpsRedirection", false))
{
    app.UseHttpsRedirection();
}

app.UseCors("AllowAll");

app.UseAuthorization();

// Root route so visiting the base URL in a browser shows online status instead of 404
app.MapGet("/", () => Results.Ok(new
{
    status = "online",
    service = "MACI Backend API",
    database = "Neon PostgreSQL",
    time = DateTime.UtcNow.ToString("o"),
    documentation = "/swagger",
    health = "/api/health"
}));

app.MapControllers();

app.Run();

// Exposes the entry point type to WebApplicationFactory<Program> in Backend.Tests.
public partial class Program { }
