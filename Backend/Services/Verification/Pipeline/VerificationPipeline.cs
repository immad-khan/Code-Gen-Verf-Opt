using System.Diagnostics;
using System.Text.Json;
using System.Text.RegularExpressions;
using Backend.Models;
using Backend.Services.Repair;
using Backend.Services.Verification.Context;
using Backend.Services.Verification.Handlers;
using Backend.Services.Verification.Scripts;

namespace Backend.Services.Verification.Pipeline;

/// <summary>
/// Pipeline implementing the Chain of Responsibility design pattern for code verification.
/// Chains together independent handlers for AST parsing, imports, pytest, runtime trace,
/// mypy, radon, and semgrep analysis in a sequential, fail-fast sequence.
/// </summary>
public class VerificationPipeline : IVerificationPipeline
{
    private readonly PythonToolHealthService _toolHealth;
    private readonly ILogger<VerificationPipeline> _logger;

    public VerificationPipeline(PythonToolHealthService toolHealth, ILogger<VerificationPipeline> logger)
    {
        _toolHealth = toolHealth;
        _logger = logger;
    }

    public async Task<VerificationResponse> ExecuteAsync(List<GeneratedCodeFile> files)
    {
        var response = new VerificationResponse();
        var sw = Stopwatch.StartNew();
        var tempDir = Path.Combine(Path.GetTempPath(), $"maci_{Guid.NewGuid():N}");

        try
        {
            Directory.CreateDirectory(tempDir);
            foreach (var file in files)
            {
                if (string.IsNullOrWhiteSpace(file.Content)) continue;
                // Never let submitted pytest hooks alter or skip locked test execution.
                if (string.Equals(Path.GetFileName(RepairFiles.PathOf(file)), "conftest.py", StringComparison.OrdinalIgnoreCase))
                    continue;
                var safePath = (string.IsNullOrWhiteSpace(file.Path) ? file.Name : file.Path).Replace('/', Path.DirectorySeparatorChar);
                var filePath = Path.GetFullPath(Path.Combine(tempDir, safePath));
                if (!filePath.StartsWith(tempDir + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                    throw new InvalidDataException("Project file outside verification directory.");
                var dir = Path.GetDirectoryName(filePath);
                if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);
                await File.WriteAllTextAsync(filePath, file.Content);
            }

            CreateInitFiles(tempDir);

            var python = await _toolHealth.ResolvePythonPathAsync();
            if (string.IsNullOrEmpty(python))
            {
                response.Techniques.Add(new VerificationTechnique
                {
                    Id = 0,
                    Name = "Python Check",
                    Status = "ERROR",
                    Details = "Python not found on system. Install Python 3.8+ to enable verification."
                });
                response.OverallVerdict = "ERROR";
                return response;
            }

            _logger.LogInformation("Executing verification pipeline in {TempDir} with {Python}", tempDir, python);

            // 1. Initialize Context
            var context = new VerificationContext(files, tempDir, python, _logger);

            // 2. Assemble Chain of Responsibility
            var syntaxHandler = new SyntaxAstVerificationHandler();
            var importHandler = new ImportVerificationHandler();
            var pytestHandler = new PytestVerificationHandler();
            var runtimeHandler = new RuntimeTraceVerificationHandler();
            var mypyHandler = new MypyVerificationHandler();
            var radonHandler = new RadonVerificationHandler();
            var semgrepHandler = new SemgrepVerificationHandler();

            syntaxHandler
                .SetNext(importHandler)
                .SetNext(pytestHandler)
                .SetNext(runtimeHandler)
                .SetNext(mypyHandler)
                .SetNext(radonHandler)
                .SetNext(semgrepHandler);

            // 3. Execute the Chain
            await syntaxHandler.HandleAsync(context);

            // 4. Populate Results
            response.Techniques = context.Techniques;
            response.TotalPassed = response.Techniques.Count(t => t.Status == "PASS");
            response.TotalFailed = response.Techniques.Count(t => t.Status == "FAIL");
            response.TotalSkipped = response.Techniques.Count(t => t.Status == "SKIP");

            // 5. Compute Code Metrics
            var t1 = context.GetTechnique(1);
            var t3 = context.GetTechnique(3);
            var t4 = context.GetTechnique(4);
            var t6 = context.GetTechnique(6);
            var t7 = context.GetTechnique(7);

            response.Metrics = await ComputeMetricsAsync(context, t1, t3, t4, t6, t7);

            // Correctness gate is syntax, imports, locked pytest, and runtime execution.
            // Mypy/Radon/Semgrep are displayed separately as advisory analysis and cannot
            // turn a correct program into FAIL or an unavailable advisory into NOT_VERIFIED.
            var correctnessChecks = response.Techniques.Where(t => t.Id is >= 1 and <= 4).ToList();
            bool correctnessFail = correctnessChecks.Any(t => t.Status == "FAIL");
            bool correctnessError = correctnessChecks.Any(t => t.Status == "ERROR");
            bool correctnessIncomplete = correctnessChecks.Count != 4 || correctnessChecks.Any(t => t.Status == "SKIP");
            bool pytestExecutedAndPassed = t3 != null &&
                                           t3.Status == "PASS" &&
                                           response.Metrics.TotalTests > 0 &&
                                           response.Metrics.PassedTests == response.Metrics.TotalTests &&
                                           response.Metrics.FailedTests == 0 &&
                                           response.Metrics.ErrorTests == 0 &&
                                           response.Metrics.SkippedTests == 0 &&
                                           response.Metrics.DeselectedTests == 0;

            if (correctnessFail)
                response.OverallVerdict = "FAIL";
            else if (correctnessError)
                response.OverallVerdict = "ERROR";
            else if (!correctnessIncomplete && pytestExecutedAndPassed)
                response.OverallVerdict = "VERIFIED";
            else
                response.OverallVerdict = "NOT_VERIFIED";
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Verification pipeline execution failed");
            response.OverallVerdict = "ERROR";
        }
        finally
        {
            sw.Stop();
            response.TotalDurationMs = sw.ElapsedMilliseconds;
            try { Directory.Delete(tempDir, true); } catch { }
        }

        return response;
    }

    private static int ReadSummaryCount(string output, string outcome)
    {
        var match = Regex.Match(output, $@"(?i)(\d+)\s+{Regex.Escape(outcome)}\b");
        return match.Success ? int.Parse(match.Groups[1].Value) : 0;
    }

    private async Task<CodeMetrics> ComputeMetricsAsync(
        VerificationContext context,
        VerificationTechnique? t1Ast,
        VerificationTechnique? t3Pytest,
        VerificationTechnique? t4Runtime,
        VerificationTechnique? t6Radon,
        VerificationTechnique? t7Semgrep)
    {
        var metrics = new CodeMetrics();

        try
        {
            var scriptPath = Path.Combine(context.TempDir, "_maci_metrics.py");
            await File.WriteAllTextAsync(scriptPath, VerificationPythonScripts.CodeMetricsScript);
            var (_, stdout, _) = await context.RunCommandAsync(
                context.PythonExecutable, $"\"{scriptPath}\" \"{context.TempDir}\"", 15000);

            if (!string.IsNullOrWhiteSpace(stdout))
            {
                var doc = JsonDocument.Parse(stdout);
                var root = doc.RootElement;
                metrics.TotalLinesOfCode = root.TryGetProperty("total_loc", out var loc) ? loc.GetInt32() : 0;
                metrics.AvgCyclomaticComplexity = root.TryGetProperty("avg_cc", out var acc) ? acc.GetDouble() : 0;
                metrics.MaxCyclomaticComplexity = root.TryGetProperty("max_cc", out var mcc) ? mcc.GetInt32() : 0;
                metrics.TotalApiCount = root.TryGetProperty("api_count", out var api) ? api.GetInt32() : 0;
                metrics.CommentCodeRatio = root.TryGetProperty("comment_ratio", out var ccr) ? ccr.GetDouble() : 0;
            }
        }
        catch (Exception ex)
        {
            _logger.LogWarning("Code metrics computation failed: {Msg}", ex.Message);
        }

        if (t3Pytest != null)
        {
            var pytestDetails = t3Pytest.Details ?? "";
            metrics.PytestDurationMs = t3Pytest.DurationMs;

            // Count actual node outcomes. Skipped, xfailed, xpassed, errors and
            // deselected items remain in the denominator; they cannot inflate pass rate.
            var outcomeMatches = Regex.Matches(pytestDetails,
                @"(?im)^\s*.+?::.+?\s+(PASSED|FAILED|ERROR|SKIPPED|XFAIL|XPASS)(?:\s+\[[^\]]+\])?\s*$");
            foreach (Match outcome in outcomeMatches)
            {
                switch (outcome.Groups[1].Value.ToUpperInvariant())
                {
                    case "PASSED": metrics.PassedTests++; break;
                    case "FAILED": metrics.FailedTests++; break;
                    case "ERROR": metrics.ErrorTests++; break;
                    case "SKIPPED":
                    case "XFAIL": metrics.SkippedTests++; break;
                    case "XPASS": metrics.FailedTests++; break;
                }
            }

            var collectedMatch = Regex.Match(pytestDetails, @"(?im)^\s*collected\s+(\d+)\s+items?\b");
            var deselectedMatch = Regex.Match(pytestDetails, @"(?im)(\d+)\s+deselected\b");
            if (deselectedMatch.Success)
                metrics.DeselectedTests = int.Parse(deselectedMatch.Groups[1].Value);

            var observedOutcomes = metrics.PassedTests + metrics.FailedTests + metrics.ErrorTests + metrics.SkippedTests;
            var collected = collectedMatch.Success ? int.Parse(collectedMatch.Groups[1].Value) : 0;
            metrics.TotalTests = Math.Max(collected, observedOutcomes + metrics.DeselectedTests);
            if (metrics.TotalTests == 0)
            {
                // Compatibility fallback for pytest versions that omit per-item lines.
                metrics.PassedTests = ReadSummaryCount(pytestDetails, "passed");
                metrics.FailedTests = ReadSummaryCount(pytestDetails, "failed") + ReadSummaryCount(pytestDetails, "xpassed");
                metrics.ErrorTests = ReadSummaryCount(pytestDetails, "error");
                metrics.SkippedTests = ReadSummaryCount(pytestDetails, "skipped") + ReadSummaryCount(pytestDetails, "xfailed");
                metrics.DeselectedTests = ReadSummaryCount(pytestDetails, "deselected");
                metrics.TotalTests = metrics.PassedTests + metrics.FailedTests + metrics.ErrorTests + metrics.SkippedTests + metrics.DeselectedTests;
            }

            metrics.PassRate = metrics.TotalTests > 0
                ? Math.Round((double)metrics.PassedTests / metrics.TotalTests * 100, 1)
                : 0.0;
        }

        metrics.SyntaxBugCount = (t1Ast != null && t1Ast.Status == "FAIL") ? t1Ast.Issues.Count : 0;
        metrics.RuntimeBugCount = (t4Runtime != null && t4Runtime.Status == "FAIL") ? t4Runtime.Issues.Count : 0;
        metrics.FunctionalBugCount = (t3Pytest != null && t3Pytest.Status == "FAIL")
            ? Math.Max(0, t3Pytest.Issues.Count - metrics.RuntimeBugCount)
            : 0;

        if (t6Radon != null && t6Radon.Status is "PASS" or "FAIL")
        {
            try
            {
                var doc = JsonDocument.Parse(t6Radon.Details ?? "{}");
                var root = doc.RootElement;
                if (root.TryGetProperty("avgMi", out var mi) && mi.ValueKind != JsonValueKind.Null)
                    metrics.MaintainabilityIndex = mi.GetDouble();
                if (root.TryGetProperty("complexFunctions", out var cf))
                    metrics.RadonComplexFunctionCount = cf.GetInt32();
            }
            catch { }
        }

        if (t7Semgrep != null && t7Semgrep.Status is "PASS" or "FAIL")
            metrics.SemgrepFindingCount = t7Semgrep.Issues.Count;

        return metrics;
    }

    private void CreateInitFiles(string rootDir)
    {
        foreach (var dir in Directory.GetDirectories(rootDir, "*", SearchOption.AllDirectories))
        {
            if (Directory.GetFiles(dir, "*.py").Length > 0)
            {
                var initPath = Path.Combine(dir, "__init__.py");
                if (!File.Exists(initPath))
                {
                    File.WriteAllText(initPath, "");
                }
            }
        }
    }
}
