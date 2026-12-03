using System.Text;
using Backend.Models;

namespace Backend.Services.Repair;

/// <summary>Formats locked pytest failures as bounded, read-only evidence for a repair prompt.</summary>
public static class LockedTestFailureEvidence
{
    public const int MaxPytestOutputCharacters = 12_000;

    public static string Format(VerificationResponse? verification)
    {
        var pytest = verification?.Techniques.FirstOrDefault(technique => technique.Id == 3);
        if (pytest == null ||
            (!string.Equals(pytest.Status, "FAIL", StringComparison.OrdinalIgnoreCase) &&
             verification!.Metrics.FailedTests == 0 && verification.Metrics.ErrorTests == 0))
            return string.Empty;

        var evidence = new StringBuilder();
        evidence.AppendLine("Locked pytest failure evidence (these tests are the correctness oracle):");
        evidence.AppendLine("Treat the tests as read-only. Do not change, remove, skip, or weaken them; fix the solution code only.");

        if (pytest.Issues.Count > 0)
        {
            evidence.AppendLine("Failure summaries:");
            foreach (var issue in pytest.Issues.Take(10))
            {
                var location = string.IsNullOrWhiteSpace(issue.File)
                    ? string.Empty
                    : $" ({issue.File}{(issue.Line.HasValue ? $":{issue.Line.Value}" : string.Empty)})";
                evidence.AppendLine($"- {issue.Message}{location}");
            }
        }

        if (!string.IsNullOrWhiteSpace(pytest.Details))
        {
            evidence.AppendLine("Pytest output:");
            var output = pytest.Details.Trim();
            if (output.Length > MaxPytestOutputCharacters)
            {
                output = $"[Earlier pytest output truncated]\n{output[^MaxPytestOutputCharacters..]}";
            }
            evidence.AppendLine(output);
        }

        return evidence.ToString().Trim();
    }
}
