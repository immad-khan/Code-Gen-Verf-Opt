# VeriFlow project diagrams

These editable, monochrome diagrams describe the complete VeriFlow application: the React workbench, ASP.NET Core API, generation and repair services, web verification gates, the integrated Python optimizer, and the benchmark/research path. Each `.drawio` file can be opened or edited in [diagrams.net](https://app.diagrams.net/) with **File → Open From → Device**.

## Diagram index

- `verification_workflow.drawio` — complete user workflow from prompt or benchmark selection through code generation, locked verification, repair, optional Pyodide optimization, locked re-verification, and final reporting; its second page details verification gates and outcomes.
- `verification_architecture.drawio` — system components and boundaries: browser workbench, API/services, LLM providers, server-side verification, Pyodide worker, benchmark tooling, and persistence/configuration.
- `verification_pipeline.drawio` — ordered correctness gates and the conditional performance-optimization/retest path.
- `verification_sequence.drawio` — end-to-end request/response sequence, with the locked suite retained for the optimizer retest.
- `verification_class_diagram.drawio` — high-level generic project-domain model; it is intentionally not an exhaustive source-code UML inventory.

## Notation and scope

- All diagrams use a black-and-white visual style; labels and connectors carry the distinctions.
- Hypothesis runs only when supported. Not-run checks are skipped/incomplete, never a pass.
- Custom overfitting/evasion patterns, syntax, imports, locked pytest outcomes, runtime exceptions, and measured resource limits are correctness gates. mypy, radon, and general security findings are advisory.
- Automatic optimization starts only after the baseline is `VERIFIED`. The optimizer runs in a browser Web Worker using Pyodide/WASM; any candidate must pass its internal differential checks, meet the benchmark trust threshold, and pass the same locked backend suite before it replaces the baseline.
- These diagrams describe intended application behavior and do not assert that every optional check applies to every task. See `../BENCHMARKS.md` and `../src/optimizer/README.md` for limitations and optimizer provenance.
