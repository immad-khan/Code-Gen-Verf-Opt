using System.Diagnostics;
using System.Text.RegularExpressions;
using Backend.Models;
using Backend.Services.Verification.Context;

namespace Backend.Services.Verification.Handlers;

/// <summary>
/// Technique 3: Executes generated pytest unit test suites inside an isolated test sandbox.
/// </summary>
public class PytestVerificationHandler : VerificationHandlerBase
{
    protected override async Task ExecuteAsync(VerificationContext context)
    {
        var technique = new VerificationTechnique { Id = 3, Name = "Unit Test Execution (pytest)" };
        var sw = Stopwatch.StartNew();
        string? resourceReportPath = null;
        var resourceLimitBytes = 512L * 1024 * 1024;

        try
        {
            // A trusted runner launched in isolated Python mode prevents candidate files such as
            // pytest.py, pytest.ini, pyproject.toml, or plugin modules from controlling collection.
            var configPath = Path.Combine(context.TempDir, ".maci_pytest.ini");
            var runnerPath = Path.Combine(context.TempDir, ".maci_pytest_runner.py");
            resourceReportPath = Path.Combine(context.TempDir, ".maci_pytest_report.json");
            if (long.TryParse(Environment.GetEnvironmentVariable("MACI_PYTEST_MEMORY_LIMIT_BYTES"), out var configuredLimit) && configuredLimit > 0)
                resourceLimitBytes = configuredLimit;
            await File.WriteAllTextAsync(configPath, "[pytest]\npython_files = test_*.py *_test.py\n");
            await File.WriteAllTextAsync(runnerPath, """
                import json
                import os
                import sys
                import tracemalloc

                os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
                os.environ["PYTEST_ADDOPTS"] = ""
                os.environ["PYTEST_PLUGINS"] = ""
                import pytest

                class TrustedRuntimeReport:
                    def __init__(self):
                        self.runtime_errors = []

                    def pytest_runtest_makereport(self, item, call):
                        if (call.excinfo is not None
                                and not issubclass(call.excinfo.type, AssertionError)):
                            self.runtime_errors.append({
                                "nodeId": item.nodeid,
                                "phase": call.when,
                                "errorType": call.excinfo.type.__name__,
                                "message": str(call.excinfo.value)[:1000],
                            })

                config_path, project_dir, report_path = sys.argv[1:4]
                args = ["-c", config_path, "--rootdir=" + project_dir,
                        "--confcutdir=" + project_dir, "--noconftest", project_dir,
                        "--tb=short", "-v", "-rP", "--no-header", "--color=no"]
                runtime_report = TrustedRuntimeReport()
                tracemalloc.start()
                exit_code = pytest.main(args, plugins=[runtime_report])
                _, peak_bytes = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                with open(report_path, "w", encoding="utf-8") as report:
                    json.dump({"peakBytes": peak_bytes, "runtimeErrors": runtime_report.runtime_errors,
                               "pytestExitCode": int(exit_code)}, report)
                raise SystemExit(exit_code)
                """);
            var (exitCode, stdout, stderr) = await context.RunCommandAsync(
                context.PythonExecutable,
                $"-I \"{runnerPath}\" \"{configPath}\" \"{context.TempDir}\" \"{resourceReportPath}\"",
                20000);

            var output = $"{stdout}\n{stderr}\n[Maci] Isolated runner used server-controlled pytest configuration; submitted test hooks/configuration are not trusted.".Trim();
            technique.Details = output;

            if (exitCode != 0 && output.Contains("No module named", StringComparison.OrdinalIgnoreCase) &&
                output.Contains("pytest", StringComparison.OrdinalIgnoreCase))
            {
                technique.Status = "SKIP";
                technique.Details = "pytest not installed. Run: pip install pytest";
                sw.Stop();
                technique.DurationMs = sw.ElapsedMilliseconds;
                context.AddTechnique(technique);
                context.AddTechnique(new VerificationTechnique
                {
                    Id = 8,
                    Name = "Pytest Resource Measurement",
                    Status = "ERROR",
                    Details = "Resource measurement did not run because pytest is unavailable."
                });
                return;
            }

            if (exitCode < 0 && !stderr.Contains("timed out", StringComparison.OrdinalIgnoreCase))
            {
                technique.Status = "ERROR";
            }
            else if (exitCode == 0)
            {
                technique.Status = "PASS";
                if (Regex.IsMatch(output, @"\d+\s+(?:skipped|xfailed|deselected)", RegexOptions.IgnoreCase))
                    technique.Status = "SKIP";
                if (Regex.IsMatch(output, @"\d+\s+xpassed", RegexOptions.IgnoreCase))
                    technique.Status = "FAIL";
            }
            else if (exitCode == 5)
            {
                technique.Status = "SKIP";
                technique.Details = $"Pytest collected no runnable test items.\n{output}";
            }
            else
            {
                technique.Status = "FAIL";
                if (stderr.Contains("timed out", StringComparison.OrdinalIgnoreCase))
                    technique.Details = $"Pytest exceeded the 20 second time limit.\n{output}";
                else if (string.IsNullOrWhiteSpace(stdout) && string.IsNullOrWhiteSpace(stderr))
                    technique.Details = $"Pytest exited with code {exitCode} and returned no output.";

                var errorLines = output.Split('\n')
                    .Where(l => l.Contains("FAILED") || l.Contains("ERROR") || l.Contains("assert"))
                    .Take(10)
                    .ToList();

                foreach (var rawLine in errorLines)
                {
                    string? snippetFile = null;
                    int? snippetLineNo = null;
                    var pathMatch = Regex.Match(rawLine, @"([\w/\\][\w./\\]+\.py)(?::(\d+))?");
                    if (pathMatch.Success)
                    {
                        snippetFile = pathMatch.Groups[1].Value;
                        if (pathMatch.Groups[2].Success && int.TryParse(pathMatch.Groups[2].Value, out var ln))
                            snippetLineNo = ln;
                    }

                    technique.Issues.Add(new VerificationIssue
                    {
                        File = snippetFile ?? "",
                        Line = snippetLineNo,
                        Message = rawLine.Trim(),
                        Severity = "ERROR",
                        CodeSnippet = context.GetCodeSnippet(snippetFile, snippetLineNo)
                    });
                }
            }
        }
        catch (Exception ex)
        {
            technique.Status = "ERROR";
            technique.Details = $"pytest execution error: {ex.Message}";
        }

        sw.Stop();
        technique.DurationMs = sw.ElapsedMilliseconds;
        context.AddTechnique(technique);

        var resourceTechnique = new VerificationTechnique
        {
            Id = 8,
            Name = "Pytest Resource Measurement"
        };
        try
        {
            if (resourceReportPath != null && File.Exists(resourceReportPath))
            {
                using var report = System.Text.Json.JsonDocument.Parse(await File.ReadAllTextAsync(resourceReportPath));
                var peak = report.RootElement.GetProperty("peakBytes").GetInt64();
                resourceTechnique.Status = peak > resourceLimitBytes ? "FAIL" : "PASS";
                resourceTechnique.Details = $"Measured tracemalloc peak: {peak:N0} bytes; configured limit: {resourceLimitBytes:N0} bytes.";
                if (peak > resourceLimitBytes)
                    resourceTechnique.Issues.Add(new VerificationIssue
                    {
                        Message = resourceTechnique.Details,
                        Severity = "ERROR"
                    });
            }
            else
            {
                resourceTechnique.Status = "ERROR";
                resourceTechnique.Details = "No trusted tracemalloc report was produced (pytest may have timed out or the runner failed).";
            }
        }
        catch (Exception ex)
        {
            resourceTechnique.Status = "ERROR";
            resourceTechnique.Details = $"Could not read trusted resource measurement: {ex.Message}";
        }
        context.AddTechnique(resourceTechnique);
    }
}
