using System.Text.Json;
using System.Text.Json.Serialization;

namespace Backend.Models;

public sealed class PipelineSnapshotRequest
{
    [JsonPropertyName("id")]
    public Guid? Id { get; set; }

    [JsonPropertyName("prompt")]
    public string Prompt { get; set; } = "";

    [JsonPropertyName("provider")]
    public string Provider { get; set; } = "";

    [JsonPropertyName("model")]
    public string Model { get; set; } = "";

    [JsonPropertyName("stage")]
    public string Stage { get; set; } = "prompt";

    [JsonPropertyName("generatedFiles")]
    public JsonElement GeneratedFiles { get; set; }

    [JsonPropertyName("state")]
    public JsonElement State { get; set; }
}

public sealed class PipelineHistoryItem
{
    [JsonPropertyName("id")]
    public Guid Id { get; set; }

    [JsonPropertyName("prompt")]
    public string Prompt { get; set; } = "";

    [JsonPropertyName("provider")]
    public string Provider { get; set; } = "";

    [JsonPropertyName("model")]
    public string Model { get; set; } = "";

    [JsonPropertyName("stage")]
    public string Stage { get; set; } = "prompt";

    [JsonPropertyName("createdAt")]
    public DateTime CreatedAt { get; set; }
}

public sealed class PipelineSnapshotResponse
{
    [JsonPropertyName("id")]
    public Guid Id { get; set; }

    [JsonPropertyName("prompt")]
    public string Prompt { get; set; } = "";

    [JsonPropertyName("provider")]
    public string Provider { get; set; } = "";

    [JsonPropertyName("model")]
    public string Model { get; set; } = "";

    [JsonPropertyName("stage")]
    public string Stage { get; set; } = "prompt";

    [JsonPropertyName("state")]
    public JsonElement State { get; set; }
}
