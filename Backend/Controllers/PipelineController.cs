using System.Text.Json;
using Backend.Data;
using Backend.Data.Entities;
using Backend.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace Backend.Controllers;

[ApiController]
[Route("api/pipeline")]
public sealed class PipelineController : ControllerBase
{
    private readonly AppDbContext? _db;

    public PipelineController(AppDbContext? db = null) => _db = db;

    [HttpPost("snapshot")]
    public async Task<IActionResult> SaveSnapshot([FromBody] PipelineSnapshotRequest request)
    {
        if (_db == null)
            return StatusCode(503, new { error = "Database is not configured." });
        if (string.IsNullOrWhiteSpace(request.Prompt))
            return BadRequest(new { error = "Prompt is required." });
        if (request.State.ValueKind is JsonValueKind.Undefined or JsonValueKind.Null)
            return BadRequest(new { error = "Pipeline state is required." });

        var entity = request.Id.HasValue
            ? await _db.AuditGenerations.FirstOrDefaultAsync(x => x.Id == request.Id.Value)
            : null;
        if (entity == null)
        {
            entity = new AuditGenerationEntity();
            _db.AuditGenerations.Add(entity);
        }

        entity.Prompt = request.Prompt;
        entity.Provider = request.Provider ?? "";
        entity.ModelUsed = request.Model ?? "";
        entity.PipelineStage = request.Stage ?? "prompt";
        entity.GeneratedFilesJson = request.GeneratedFiles.ValueKind is JsonValueKind.Undefined or JsonValueKind.Null
            ? "[]"
            : request.GeneratedFiles.GetRawText();
        entity.PipelineStateJson = request.State.GetRawText();
        entity.ProcessingTimeMs = 0;
        entity.CreatedAt = entity.CreatedAt == default ? DateTime.UtcNow : entity.CreatedAt;
        await _db.SaveChangesAsync();

        return Ok(new { id = entity.Id });
    }

    [HttpGet("history")]
    public async Task<IActionResult> History([FromQuery] int limit = 30)
    {
        if (_db == null)
            return StatusCode(503, new { error = "Database is not configured." });

        var items = await _db.AuditGenerations
            .Where(x => x.PipelineStateJson != "{}")
            .OrderByDescending(x => x.CreatedAt)
            .Take(Math.Clamp(limit, 1, 100))
            .Select(x => new PipelineHistoryItem
            {
                Id = x.Id,
                Prompt = x.Prompt,
                Provider = x.Provider,
                Model = x.ModelUsed,
                Stage = x.PipelineStage,
                CreatedAt = x.CreatedAt
            })
            .ToListAsync();
        return Ok(items);
    }

    [HttpGet("snapshot/{id:guid}")]
    public async Task<IActionResult> GetSnapshot(Guid id)
    {
        if (_db == null)
            return StatusCode(503, new { error = "Database is not configured." });

        var entity = await _db.AuditGenerations.FindAsync(id);
        if (entity == null || entity.PipelineStateJson == "{}") return NotFound();

        return Content($"{{\"id\":{JsonSerializer.Serialize(entity.Id)},\"prompt\":{JsonSerializer.Serialize(entity.Prompt)},\"provider\":{JsonSerializer.Serialize(entity.Provider)},\"model\":{JsonSerializer.Serialize(entity.ModelUsed)},\"stage\":{JsonSerializer.Serialize(entity.PipelineStage)},\"state\":{entity.PipelineStateJson}}}", "application/json");
    }
}
