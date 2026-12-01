# MACI Project Walkthrough — The Full Picture

## What MACI Is

**MACI** (Multi-Agent Code Intelligence) is a web-based tool that:
1. Takes a natural-language prompt from the user
2. Generates a full Python project (FastAPI + Pydantic + pytest) via an LLM
3. Verifies the generated code for correctness, security, and quality

It has a **React/Vite frontend** and a **C#/.NET backend**.

---

## Current Architecture

```mermaid
graph LR
    subgraph Frontend ["React + Vite (TypeScript)"]
        S1["Step 1: Prompt Input"]
        S2["Step 2: Code Output"]
        S3["Step 3: Verification Report"]
        AI["aiService.ts — LLM calls"]
        AN["analyzer.ts — Client-side analysis"]
    end
    subgraph Backend ["C# .NET Backend (port 5000)"]
        VC["VerificationController"]
        VS["VerificationService.cs (43 KB)"]
    end
    S1 -->|prompt| AI -->|generated code| S2 --> S3
    S2 -->|files[]| VC --> VS -->|VerificationResponse| S3
    S1 --> AN -->|findings, technique matrix| S3
```

### Frontend (3-step pipeline)

| Step | Component | What it does |
|------|-----------|-------------|
| 1 | [Step1Input.tsx](file:///d:/Desktop/MACI/src/components/Step1Input.tsx) | Textarea for NL prompt; sends to LLM via `aiService.ts` |
| 2 | [Step2CodeOutput.tsx](file:///d:/Desktop/MACI/src/components/Step2CodeOutput.tsx) | Shows generated files (tree view, source viewer, sandbox tab, agent logs) |
| 3 | [Step3Verification.tsx](file:///d:/Desktop/MACI/src/components/Step3Verification.tsx) | Full audit report: findings, technique matrix, security checklist, merge gate, radar chart, recommended tests, CI/CD YAML |

Supporting components: `Header`, `PipelineNav`, `ProcessingOverlay`, `ExportModal`, `ApiSettingsModal`, `PrintReport`, and `VisualFileTree`.

### Backend (C# .NET)

- [VerificationService.cs](file:///d:/Desktop/MACI/Backend/Services/VerificationService.cs) (43 KB) — the heavy lifter. Runs the 7 verification techniques (AST parsing, import checks, pytest, runtime analysis, mypy, radon, semgrep) against generated Python code.
- [VerificationController.cs](file:///d:/Desktop/MACI/Backend/Controllers/VerificationController.cs) — REST endpoint at `POST /api/verification`.
- [AiService.cs](file:///d:/Desktop/MACI/Backend/Services/AiService.cs) — server-side LLM proxy.

### Client-side analysis

[analyzer.ts](file:///d:/Desktop/MACI/src/analyzer.ts) (43 KB) performs a parallel client-side pass: pattern-based security scanning, style checks, and produces the `findings[]`, `techniqueMatrix[]`, and `securityChecklist[]` that populate the Step 3 report. This runs even if the backend is offline.

---

## Python verification and benchmark package (`tivr/`)

The current Python research runner is the `tivr` package. The older standalone prototype under `files/` has been removed; its design notes and modules had been superseded by this package.

### Pipeline

```text
task dataset → LLM generation/cache → isolated verification → taxonomy diagnosis
            → bounded repair (selected failing tasks) → metrics and run artifacts
```

The benchmark runner is invoked with `python -m tivr.run_benchmark`. It uses the current run configuration, generation cache, taxonomy, verification reports, and metrics modules rather than the archived prototype loop.

### Current module map

| Module | Responsibility |
|---|---|
| `tivr/config.py`, `tivr/llm_client.py` | Validated run settings and live/mock OpenAI-compatible clients. |
| `tivr/extract.py`, `tivr/prompts.py` | Candidate extraction, generation prompts, and repair feedback. |
| `tivr/verifier.py`, `tivr/verify/` | Candidate project verification and specialized checks, including differential and metadata-supported probes. |
| `tivr/schemas.py`, `tivr/taxonomy.py`, `tivr/taxonomy_def.py` | Structured findings/reports and taxonomy mapping. |
| `tivr/cache.py`, `tivr/rundir.py`, `tivr/sampling.py`, `tivr/metrics.py` | Reproducible run/cache management, repair sampling, and benchmark summaries. |
| `tivr/scripts/` | Dataset-suite preparation utilities. |

### Relationship to the web application

The Python benchmark runner and the ASP.NET Core backend are separate execution paths. The web application continues to use the C# services for its interactive workflow; the Python package is used for controlled research and benchmark runs. The shared taxonomy files under `shared/` keep their cross-runtime taxonomy contract aligned.

For current measured coverage and limitations, see [`BENCHMARKS.md`](BENCHMARKS.md). For the repository's editable verification diagrams, see [`diagram/README.md`](diagram/README.md).

---

## Summary

The repository contains a React frontend and C# backend for interactive code generation and verification, alongside the separate `tivr/` Python package for reproducible benchmark experiments. The old duplicate prototype source tree has been removed; these are the maintained code paths.
