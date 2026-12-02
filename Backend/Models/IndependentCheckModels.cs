using System.Collections.Generic;
using System.Text.Json.Serialization;

namespace Backend.Models;

/// <summary>
/// Individual prompt example evaluation result (labeled "from prompt").
/// </summary>
public class PromptExampleResult
{
    [JsonPropertyName("example")]
    public string Example { get; set; } = "";

    [JsonPropertyName("input")]
    public string Input { get; set; } = "";

    [JsonPropertyName("expected")]
    public string Expected { get; set; } = "";

    [JsonPropertyName("actual")]
    public string Actual { get; set; } = "";

    [JsonPropertyName("passed")]
    public bool Passed { get; set; }

    [JsonPropertyName("error")]
    public string? Error { get; set; }
}

/// <summary>
/// Check 1: Prompt Examples Check (runs examples written in user prompt as extra tests).
/// </summary>
public class PromptExamplesCheckResult
{
    [JsonPropertyName("executed")]
    public bool Executed { get; set; }

    [JsonPropertyName("totalExamples")]
    public int TotalExamples { get; set; }

    [JsonPropertyName("passedExamples")]
    public int PassedExamples { get; set; }

    [JsonPropertyName("failedExamples")]
    public int FailedExamples { get; set; }

    [JsonPropertyName("examples")]
    public List<PromptExampleResult> Examples { get; set; } = new();

    [JsonPropertyName("warnings")]
    public List<string> Warnings { get; set; } = new();
}

/// <summary>
/// Check 2: Fuzz Check via Hypothesis (derives inputs from signature type hints, checks exceptions, return type, timeouts).
/// </summary>
public class FuzzCheckResult
{
    [JsonPropertyName("executed")] public bool Executed { get; set; }
    [JsonPropertyName("inputsTried")] public int InputsTried { get; set; }
    [JsonPropertyName("successfulCalls")] public int SuccessfulCalls { get; set; }
    [JsonPropertyName("hasUnexpectedException")] public bool HasUnexpectedException { get; set; }
    [JsonPropertyName("expectedRejections")] public int ExpectedRejections { get; set; }
    [JsonPropertyName("expectedExceptionCount")] public int ExpectedExceptionCount { get; set; }
    [JsonPropertyName("expectedExceptions")] public List<string> ExpectedExceptions { get; set; } = new();
    [JsonPropertyName("unexpectedExceptionCount")] public int UnexpectedExceptionCount { get; set; }
    [JsonPropertyName("unexpectedExceptions")] public List<string> UnexpectedExceptions { get; set; } = new();
    [JsonPropertyName("hasWrongReturnType")] public bool HasWrongReturnType { get; set; }
    [JsonPropertyName("wrongReturnTypeCount")] public int WrongReturnTypeCount { get; set; }
    [JsonPropertyName("returnTypeChecked")] public bool ReturnTypeChecked { get; set; }
    [JsonPropertyName("expectedReturnType")] public string? ExpectedReturnType { get; set; }
    [JsonPropertyName("observedReturnTypes")] public List<string> ObservedReturnTypes { get; set; } = new();
    [JsonPropertyName("slowCallCount")] public int SlowCallCount { get; set; }
    [JsonPropertyName("durationThresholdMs")] public int DurationThresholdMs { get; set; }
    [JsonPropertyName("inputTypeSource")] public string? InputTypeSource { get; set; }
    [JsonPropertyName("maxDurationMs")] public double? MaxDurationMs { get; set; }
    [JsonPropertyName("hasTimeout")] public bool HasTimeout { get; set; }
    [JsonPropertyName("timedOut")] public bool TimedOut { get; set; }
    [JsonPropertyName("harnessError")] public string? HarnessError { get; set; }
    [JsonPropertyName("failureDetails")] public string? FailureDetails { get; set; }
    [JsonPropertyName("warnings")] public List<string> Warnings { get; set; } = new();
}

/// <summary>Two non-gating advisory checks; neither changes the pytest verdict.</summary>
public class IndependentChecksResult
{
    [JsonPropertyName("promptExamples")]
    public PromptExamplesCheckResult PromptExamples { get; set; } = new();

    [JsonPropertyName("fuzzCheck")]
    public FuzzCheckResult FuzzCheck { get; set; } = new();

    [JsonPropertyName("allWarnings")]
    public List<string> AllWarnings { get; set; } = new();
}
