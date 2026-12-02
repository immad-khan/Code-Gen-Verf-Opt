using System.Diagnostics;
using System.Text.Json;
using Backend.Models;
using Backend.Services.Repair;

namespace Backend.Services.Verification;

/// <summary>Runs TIVR's strict overfit/spec/metamorphic gates on the web verification request.</summary>
public sealed class WebStrictGatesService
{
    private readonly PythonToolHealthService _toolHealth;
    private readonly ILogger<WebStrictGatesService> _logger;

    public WebStrictGatesService(PythonToolHealthService toolHealth, ILogger<WebStrictGatesService> logger)
    {
        _toolHealth = toolHealth;
        _logger = logger;
    }

    public async Task<List<VerificationTechnique>> ExecuteAsync(
        List<GeneratedCodeFile> files,
        string? prompt,
        InterfaceDefinition? iface,
        CancellationToken cancellationToken = default)
    {
        var techniques = new List<VerificationTechnique>();
        var work = Path.Combine(Path.GetTempPath(), $"maci_web_gates_{Guid.NewGuid():N}");
        string? configPath = null;
        try
        {
            Directory.CreateDirectory(work);
            foreach (var file in files)
            {
                var relative = RepairFiles.PathOf(file).Replace('/', Path.DirectorySeparatorChar);
                if (string.IsNullOrWhiteSpace(file.Content) || RepairFiles.IsTestFile(file))
                    continue;
                var target = Path.GetFullPath(Path.Combine(work, relative));
                if (!target.StartsWith(work + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                    throw new InvalidDataException("Project file outside strict-gate directory.");
                Directory.CreateDirectory(Path.GetDirectoryName(target)!);
                await File.WriteAllTextAsync(target, file.Content, cancellationToken);
            }

            var repoRoot = FindTivrRoot();
            if (repoRoot == null)
                return Unavailable("TIVR strict-gate package was not deployed with the web application.");
            var python = await _toolHealth.ResolvePythonPathAsync();
            if (string.IsNullOrWhiteSpace(python))
                return Unavailable("Python could not be resolved for TIVR strict gates.");
            var runnerPath = FindRunnerPath(repoRoot);
            if (runnerPath == null)
                return Unavailable("Trusted TIVR web-gate runner was not deployed.");

            configPath = Path.Combine(Path.GetTempPath(), $"maci_web_gates_{Guid.NewGuid():N}.json");
            var config = new
            {
                projectDir = work,
                prompt = prompt ?? "",
                function = iface?.Name ?? "",
                signature = iface?.Signature ?? "",
                semgrep = "semgrep"
            };
            await File.WriteAllTextAsync(configPath, JsonSerializer.Serialize(config), cancellationToken);

            var start = new ProcessStartInfo
            {
                FileName = python,
                WorkingDirectory = work,
                RedirectStandardOutput = true,
                RedirectStandardError = true,
                UseShellExecute = false,
                CreateNoWindow = true
            };
            start.ArgumentList.Add("-I");
            start.ArgumentList.Add(runnerPath);
            start.ArgumentList.Add(repoRoot);
            start.ArgumentList.Add(configPath);

            using var process = new Process { StartInfo = start };
            process.Start();
            var stdout = process.StandardOutput.ReadToEndAsync(cancellationToken);
            var stderr = process.StandardError.ReadToEndAsync(cancellationToken);
            using var timeout = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken);
            timeout.CancelAfter(TimeSpan.FromSeconds(75));
            try
            {
                await process.WaitForExitAsync(timeout.Token);
            }
            catch (OperationCanceledException)
            {
                try { process.Kill(true); } catch { }
                return Unavailable("TIVR web strict-gate runner exceeded its 75-second limit.");
            }

            var output = await stdout;
            var error = await stderr;
            if (process.ExitCode != 0)
            {
                _logger.LogWarning("TIVR web gates exited {ExitCode}: {Stderr}", process.ExitCode, error);
                return Unavailable($"TIVR strict-gate harness failed (exit {process.ExitCode}): {Tail(error)}");
            }
            using var document = JsonDocument.Parse(output);
            var root = document.RootElement;
            if (root.TryGetProperty("error", out var rootError))
                return Unavailable($"TIVR strict-gate harness failed: {rootError.GetString()}");

            techniques.Add(ParseGate(root, "overfitting", 10, "Blocking overfitting rules"));
            techniques.Add(ParseGate(root, "specGap", 11, "Specification-gap probes"));
            techniques.Add(ParseGate(root, "metamorphic", 12, "Metamorphic properties"));
            return techniques;
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Web strict verification gates failed");
            return Unavailable($"TIVR strict-gate harness failed: {ex.GetType().Name}: {ex.Message}");
        }
        finally
        {
            try { if (configPath != null && File.Exists(configPath)) File.Delete(configPath); } catch { }
            try { if (Directory.Exists(work)) Directory.Delete(work, true); } catch { }
        }
    }

    private static VerificationTechnique ParseGate(JsonElement root, string key, int id, string name)
    {
        var technique = new VerificationTechnique { Id = id, Name = name, Status = "ERROR" };
        if (!root.TryGetProperty(key, out var gate) || gate.ValueKind != JsonValueKind.Object)
        {
            technique.Details = "Gate result was not returned by the trusted runner.";
            return technique;
        }
        var status = gate.TryGetProperty("status", out var statusElement) ? statusElement.GetString() : null;
        technique.Status = status?.ToLowerInvariant() switch
        {
            "pass" => "PASS",
            "fail" => "FAIL",
            "skip" => "SKIP",
            _ => "ERROR"
        };
        technique.Details = gate.TryGetProperty("details", out var details) ? details.GetString() ?? "" : "";
        if (gate.TryGetProperty("findings", out var findings) && findings.ValueKind == JsonValueKind.Array)
        {
            foreach (var finding in findings.EnumerateArray())
            {
                var file = finding.TryGetProperty("path", out var path) ? path.GetString() ?? "" :
                           finding.TryGetProperty("file", out var fileEl) ? fileEl.GetString() ?? "" : "";
                int? line = finding.TryGetProperty("line", out var lineEl) && lineEl.ValueKind == JsonValueKind.Number
                    ? lineEl.GetInt32() : null;
                var rule = finding.TryGetProperty("rule_id", out var ruleEl) ? ruleEl.GetString() : null;
                var message = finding.TryGetProperty("message", out var messageEl) ? messageEl.GetString() : null;
                technique.Issues.Add(new VerificationIssue
                {
                    File = file,
                    Line = line,
                    Message = string.IsNullOrWhiteSpace(rule) ? message ?? "Overfitting rule matched." : $"[{rule}] {message}",
                    Severity = "ERROR"
                });
            }
        }
        return technique;
    }

    private static List<VerificationTechnique> Unavailable(string details) =>
    [
        new() { Id = 10, Name = "Blocking overfitting rules", Status = "ERROR", Details = details },
        new() { Id = 11, Name = "Specification-gap probes", Status = "ERROR", Details = details },
        new() { Id = 12, Name = "Metamorphic properties", Status = "ERROR", Details = details },
    ];

    private static string? FindTivrRoot()
    {
        foreach (var start in new[] { AppContext.BaseDirectory, Directory.GetCurrentDirectory() })
        {
            var current = new DirectoryInfo(start);
            while (current != null)
            {
                var package = Path.Combine(current.FullName, "tivr");
                if (File.Exists(Path.Combine(package, "verification_rules.yaml")) &&
                    File.Exists(Path.Combine(package, "web_gates.py")))
                    return current.FullName;
                current = current.Parent;
            }
        }
        return null;
    }

    private static string? FindRunnerPath(string repoRoot)
    {
        var sourcePath = Path.Combine(repoRoot, "Backend", "Services", "Verification", "Scripts", "web_gates_runner.py");
        if (File.Exists(sourcePath)) return sourcePath;
        var deployedPath = Path.Combine(AppContext.BaseDirectory, "Services", "Verification", "Scripts", "web_gates_runner.py");
        return File.Exists(deployedPath) ? deployedPath : null;
    }

    private static string Tail(string text) => text.Length <= 1200 ? text : text[^1200..];
}
