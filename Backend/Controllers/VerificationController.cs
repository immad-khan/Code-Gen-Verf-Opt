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

        await WebVerificationChecks.CompleteAsync(result, request.Files, request.Prompt, request.Interface,
            _independentChecksService, _strictGatesService);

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

}
