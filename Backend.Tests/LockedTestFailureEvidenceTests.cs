using Backend.Models;
using Backend.Services.Repair;

namespace Backend.Tests;

public sealed class LockedTestFailureEvidenceTests
{
    [Fact]
    public void Format_IncludesAssertionAndPytestOutput_AndKeepsTestsReadOnly()
    {
        var result = new VerificationResponse
        {
            Metrics = new CodeMetrics { FailedTests = 1, TotalTests = 2 },
            Techniques =
            [
                new VerificationTechnique
                {
                    Id = 3,
                    Name = "Unit Test Execution (pytest)",
                    Status = "FAIL",
                    Details = "E assert [1, 4, 2] == [1, 2, 4]",
                    Issues = [new VerificationIssue
                    {
                        File = "test_solution.py",
                        Line = 19,
                        Message = "FAILED test_solution.py::test_interperse",
                    }],
                },
            ],
        };

        var evidence = LockedTestFailureEvidence.Format(result);

        Assert.Contains("FAILED test_solution.py::test_interperse", evidence);
        Assert.Contains("test_solution.py:19", evidence);
        Assert.Contains("E assert [1, 4, 2] == [1, 2, 4]", evidence);
        Assert.Contains("Do not change, remove, skip, or weaken them", evidence);
    }

    [Fact]
    public void Format_ReturnsEmptyWhenLockedTestsPassed()
    {
        var result = new VerificationResponse
        {
            Metrics = new CodeMetrics { PassedTests = 2, TotalTests = 2 },
            Techniques = [new VerificationTechnique { Id = 3, Status = "PASS" }],
        };

        Assert.Empty(LockedTestFailureEvidence.Format(result));
    }

    [Fact]
    public void Format_BoundsPytestOutputAndKeepsTheTail()
    {
        var longOutput = new string('x', LockedTestFailureEvidence.MaxPytestOutputCharacters + 100)
                         + "\nAssertionError: expected actual";
        var result = new VerificationResponse
        {
            Techniques = [new VerificationTechnique { Id = 3, Status = "FAIL", Details = longOutput }],
        };

        var evidence = LockedTestFailureEvidence.Format(result);

        Assert.Contains("[Earlier pytest output truncated]", evidence);
        Assert.Contains("AssertionError: expected actual", evidence);
        Assert.True(evidence.Length < LockedTestFailureEvidence.MaxPytestOutputCharacters + 300);
    }
}
