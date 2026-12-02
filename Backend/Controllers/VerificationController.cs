using System.Text.Json;
using Backend.Data;
using Backend.Data.Entities;
using Backend.Models;
using Backend.Services;
using Backend.Services.Verification;
using Microsoft.AspNetCore.Mvc;

namespace Backend.Controllers;

[ApiController]
[Route("api/[controller]")]
public class VerificationController : ControllerBase
{
    private readonly VerificationService _verificationService;
    private readonly ILockedTestStore _lockedTestStore;
    private readonly IIndependentChecksService? _independentChecksService;
    private readonly WebStrictGatesService? _strictGatesService;
    private readonly AppDbContext? _db;

    public VerificationController(
        VerificationService verificationService,
        ILockedTestStore lockedTestStore,
        IIndependentChecksService? independentChecksService = null,
        WebStrictGatesService? strictGatesService = null,
        AppDbContext? db = null)
    {
        _verificationService = verificationService;
        _lockedTestStore = lockedTestStore;
        _independentChecksService = independentChecksService;
        _strictGatesService = strictGatesService;
        _db = db;
    }

    [HttpPost]
    public async Task<IActionResult> Verify([FromBody] VerifyRequest request)
    {
        if (request.Files == null || request.Files.Count == 0)
            return BadRequest(new { error = "No files provided for verification" });

        var lockError = LockedSuiteFiles.Apply(_lockedTestStore, request.LockedTestHash, request.Files);
        if (lockError != null) return BadRequest(new { error = lockError });

        var result = await _verificationService.VerifyAsync(request.Files);

        // Prompt examples remain advisory. Hypothesis anomalies are a correctness gate;
        // unavailable fuzzing is SKIP and cannot be interpreted as a pass.
        if (_independentChecksService != null)
        {
            try
            {
                result.IndependentChecks = await _independentChecksService.ExecuteAsync(
                    request.Files, request.Prompt, request.Interface);
            }
            catch (Exception ex)
            {
                result.IndependentChecks = new IndependentChecksResult
                {
                    AllWarnings = new List<string> { $"Independent checks notice: {ex.Message}" }
                };
            }
        }

        result.Techniques.Add(BuildHypothesisGate(result.IndependentChecks?.FuzzCheck));
        if (_strictGatesService != null)
        {
            result.Techniques.AddRange(await _strictGatesService.ExecuteAsync(
                request.Files, request.Prompt, request.Interface));
        }
        else
        {
            result.Techniques.AddRange(new[] { 10, 11, 12 }.Select(id => new VerificationTechnique
            {
                Id = id,
                Name = id switch { 10 => "Blocking overfitting rules", 11 => "Specification-gap probes", _ => "Metamorphic properties" },
                Status = "ERROR",
                Details = "TIVR web strict gates are not registered; verification fails closed."
            }));
        }

        RecomputeVerdict(result);

        if (_db != null)
        {
            try
            {
                _db.VerificationRuns.Add(new VerificationEntity
                {
                    OverallVerdict = result.OverallVerdict ?? "UNKNOWN",
                    PassRate = result.Metrics.PassRate,
                    TotalPassed = result.TotalPassed,
                    TotalFailed = result.TotalFailed,
                    TotalSkipped = result.TotalSkipped,
                    TotalDurationMs = result.TotalDurationMs,
                    TechniquesJson = JsonSerializer.Serialize(result.Techniques),
                    MetricsJson = JsonSerializer.Serialize(result.Metrics),
                    CreatedAt = DateTime.UtcNow
                });
                await _db.SaveChangesAsync();
            }
            catch { }
        }
        return Ok(result);
    }

    private static VerificationTechnique BuildHypothesisGate(FuzzCheckResult? fuzz)
    {
        var gate = new VerificationTechnique { Id = 9, Name = "Hypothesis property-based inputs" };
        if (fuzz == null)
        {
            gate.Status = "SKIP";
            gate.Details = "Hypothesis did not run; no fuzz result was returned.";
            return gate;
        }

        if (!string.IsNullOrWhiteSpace(fuzz.HarnessError))
        {
            gate.Status = "ERROR";
            gate.Details = fuzz.HarnessError;
            return gate;
        }

        if (!fuzz.Executed)
        {
            gate.Status = fuzz.TimedOut || fuzz.HasTimeout ? "ERROR" : "SKIP";
            gate.Details = fuzz.FailureDetails ?? "Hypothesis did not run: no supported annotation or explicit prompt-example input types were available.";
            return gate;
        }

        if (fuzz.HasUnexpectedException || fuzz.HasWrongReturnType || fuzz.HasTimeout || fuzz.TimedOut || fuzz.SlowCallCount > 0)
        {
            gate.Status = "FAIL";
            gate.Details = fuzz.FailureDetails ?? "Hypothesis observed a correctness or resource anomaly.";
            foreach (var warning in fuzz.Warnings.Take(10))
                gate.Issues.Add(new VerificationIssue { Message = warning, Severity = "ERROR" });
            return gate;
        }

        var coverageWarnings = fuzz.Warnings
            .Where(w => w.Contains("Unsupported declared parameter type", StringComparison.OrdinalIgnoreCase))
            .ToList();
        if (coverageWarnings.Count > 0)
        {
            gate.Status = "SKIP";
            gate.Details = $"Hypothesis tried {fuzz.InputsTried} inputs but did not cover all declared parameter types: {string.Join("; ", coverageWarnings)}";
            return gate;
        }

        gate.Status = "PASS";
        gate.Details = $"Hypothesis completed {fuzz.InputsTried} generated input(s) using {fuzz.InputTypeSource ?? "reported strategy"}; no configured exception, return-type, or slow-call anomaly was observed.";
        return gate;
    }

    private static void RecomputeVerdict(VerificationResponse response)
    {
        var mandatoryIds = new HashSet<int> { 1, 2, 3, 4, 8, 9, 10 };
        var gates = response.Techniques.Where(t => mandatoryIds.Contains(t.Id) || t.Id is 11 or 12).ToList();
        bool failed = gates.Any(t => t.Status == "FAIL");
        bool errored = gates.Any(t => t.Status == "ERROR");
        bool incomplete = mandatoryIds.Any(id => response.Techniques.All(t => t.Id != id || t.Status != "PASS"));

        response.TotalPassed = response.Techniques.Count(t => t.Status == "PASS");
        response.TotalFailed = response.Techniques.Count(t => t.Status == "FAIL");
        response.TotalSkipped = response.Techniques.Count(t => t.Status == "SKIP");

        if (failed)
            response.OverallVerdict = "FAIL";
        else if (errored)
            response.OverallVerdict = "ERROR";
        else if (incomplete)
            response.OverallVerdict = "NOT_VERIFIED";
        else if (response.Metrics.TotalTests > 0 &&
                 response.Metrics.PassedTests == response.Metrics.TotalTests &&
                 response.Metrics.FailedTests == 0 && response.Metrics.ErrorTests == 0 &&
                 response.Metrics.SkippedTests == 0 && response.Metrics.DeselectedTests == 0)
            response.OverallVerdict = "VERIFIED";
        else
            response.OverallVerdict = "NOT_VERIFIED";

        response.VerdictDiagnostics.Clear();
        response.VerdictDiagnostics.Add(
            $"Passing rate (locked unit tests): {response.Metrics.PassedTests}/{response.Metrics.TotalTests} ({response.Metrics.PassRate:0.0}%). Final verdict: {response.OverallVerdict}.");
        var nonPassingGates = gates.Where(t => t.Status is "FAIL" or "ERROR" ||
            mandatoryIds.Contains(t.Id) && t.Status != "PASS").ToList();
        if (nonPassingGates.Count > 0)
        {
            foreach (var gate in nonPassingGates)
            {
                var detail = string.IsNullOrWhiteSpace(gate.Details) ? "No additional detail." : gate.Details;
                response.VerdictDiagnostics.Add($"{gate.Name}: {gate.Status} — {detail}");
            }
            response.VerdictDiagnostics.Add("The unit-test passing rate is separate from the verification score and final verdict: blocking correctness gates can independently fail, error, or remain incomplete.");
        }
        else if (response.OverallVerdict != "VERIFIED")
        {
            response.VerdictDiagnostics.Add("All returned mandatory checks passed, but the locked pytest suite did not establish a complete all-pass result.");
        }
        else
        {
            response.VerdictDiagnostics.Add("All mandatory correctness checks and all collected locked pytest items passed.");
        }
    }
}
