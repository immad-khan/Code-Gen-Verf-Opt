using Backend.Models;
using Backend.Services.Verification;

namespace Backend.Tests;

public class WebVerificationChecksTests
{
    private sealed class FakeChecks : IIndependentChecksService
    {
        public string? SeenPrompt { get; private set; }
        public InterfaceDefinition? SeenInterface { get; private set; }
        public Task<IndependentChecksResult> ExecuteAsync(List<GeneratedCodeFile> files, string? prompt,
            InterfaceDefinition? iface, CancellationToken ct = default)
        {
            SeenPrompt = prompt;
            SeenInterface = iface;
            return Task.FromResult(new IndependentChecksResult
            {
                FuzzCheck = new FuzzCheckResult { Executed = true, HasUnexpectedException = true, FailureDetails = "bad input" }
            });
        }
    }

    [Fact]
    public async Task SharedWebChecksUseTaskAndInterfaceAndReportIncompleteGates()
    {
        var checks = new FakeChecks();
        var iface = new InterfaceDefinition { Name = "f", Signature = "def f(x):" };
        var result = new VerificationResponse();
        await WebVerificationChecks.CompleteAsync(result, [], "original task", iface, checks, null);
        Assert.Equal("original task", checks.SeenPrompt);
        Assert.Same(iface, checks.SeenInterface);
        Assert.Contains(result.Techniques, t => t.Id == 9 && t.Status == "FAIL" && t.Details == "bad input");
        Assert.Contains(result.Techniques, t => t.Id == 10 && t.Status == "ERROR");
        Assert.Equal("FAIL", result.OverallVerdict);
    }
}
