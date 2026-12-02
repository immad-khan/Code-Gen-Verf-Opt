using System.Diagnostics;
using System.Text.Json;
using Backend.Models;
using Backend.Services.Verification.Context;

namespace Backend.Services.Verification.Handlers;

/// <summary>Technique 4: classifies real pytest call exceptions from the trusted runner report.</summary>
public class RuntimeTraceVerificationHandler : VerificationHandlerBase
{
    protected override async Task ExecuteAsync(VerificationContext context)
    {
        var technique = new VerificationTechnique { Id = 4, Name = "Runtime Error Detection" };
        var sw = Stopwatch.StartNew();
        var pytestResult = context.GetTechnique(3);
        var reportPath = Path.Combine(context.TempDir, ".maci_pytest_report.json");

        if (pytestResult == null || pytestResult.Status == "SKIP")
        {
            technique.Status = "SKIP";
            technique.Details = "Skipped because pytest did not execute.";
        }
        else if (!File.Exists(reportPath))
        {
            technique.Status = "ERROR";
            technique.Details = "Trusted pytest runtime report is missing; runtime behavior could not be verified.";
        }
        else
        {
            try
            {
                using var report = JsonDocument.Parse(await File.ReadAllTextAsync(reportPath));
                if (!report.RootElement.TryGetProperty("runtimeErrors", out var runtimeErrors) ||
                    runtimeErrors.ValueKind != JsonValueKind.Array)
                {
                    technique.Status = "ERROR";
                    technique.Details = "Trusted pytest report did not contain structured runtime outcomes.";
                }
                else
                {
                    foreach (var error in runtimeErrors.EnumerateArray())
                    {
                        var nodeId = error.TryGetProperty("nodeId", out var node) ? node.GetString() ?? "" : "";
                        var errorType = error.TryGetProperty("errorType", out var type) ? type.GetString() ?? "RuntimeError" : "RuntimeError";
                        var phase = error.TryGetProperty("phase", out var phaseElement) ? phaseElement.GetString() ?? "unknown" : "unknown";
                        var message = error.TryGetProperty("message", out var detail) ? detail.GetString() ?? "" : "";
                        technique.Issues.Add(new VerificationIssue
                        {
                            File = nodeId,
                            Message = string.IsNullOrWhiteSpace(message) ? $"{errorType} during pytest {phase}" : $"{errorType} during pytest {phase}: {message}",
                            Severity = "ERROR"
                        });
                    }
                    technique.Status = technique.Issues.Count == 0 ? "PASS" : "FAIL";
                    technique.Details = technique.Issues.Count == 0
                        ? "Trusted pytest instrumentation observed no non-assertion runtime exceptions."
                        : $"Trusted pytest instrumentation captured {technique.Issues.Count} call-phase runtime exception(s).";
                }
            }
            catch (Exception ex)
            {
                technique.Status = "ERROR";
                technique.Details = $"Could not read trusted pytest runtime report: {ex.GetType().Name}: {ex.Message}";
            }
        }

        sw.Stop();
        technique.DurationMs = sw.ElapsedMilliseconds;
        context.AddTechnique(technique);
    }
}
