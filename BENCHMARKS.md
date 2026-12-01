# Running a paper-aligned comparison

**Separate three results:** the web workbench gives evidence for one program; the C# Docker runner records benchmark rounds in SQLite; `tivr.run_benchmark` is the paired-cohort experiment CLI. An improvement in static findings is not a repaired program. The 29.2% in Dou et al. Table 6 is **their GPT-4 result (35/120)**, not a target for an arbitrary single run.

## Prepare once (Python 3.11)

From the repository root, using an isolated environment:

```sh
python -m pip install -r requirements-prepare.txt
PYTHONHASHSEED=0 python scripts/prepare_benchmark_suites.py --tasks-out /tmp/paper-tasks.jsonl
```

Use only the trusted, checked-in dataset records: the preparation step executes the reference implementations offline. It builds all 164 + 399 + 600 suites in `data/suites-v2/`, keyed by the SHA-256 of the original JSONL line. These generated assets are intentionally not versioned. A missing suite is an error, never a fallback to a few base assertions. There are no model calls in preparation. To prepare only the .NET integration fixtures, add `--task HumanEval/0 --task apps_plus_0581 --task apps_plus_5341`.

The two C# paths now load the same pytest source. Suite v2 turns every supplied input/output pair into a separately named pytest item, so the verification UI can show each case and its result rather than one loop-based test. EvalPlus cases use expected outputs from **all** supplied base and Plus inputs (including the special return-value oracles). The pinned Mbpp/793 record contains zero extended inputs. APPS+ function tasks compare returns, while script tasks compare stdout. The web APPS+ suite still has only the supplied 1–3 cases per task; the separate TIVR runner adds differential checks for supported function tasks. Per-run process limits and the workbench's extra checks are not the paper's original evaluation environment.

For the deployed picker, point the backend at the same prepared `data/` (e.g. read-only mount `/app/data`) and build the UI with `VITE_ENABLE_BENCHMARKS=true`. The normal custom-prompt flow does not require the datasets. Run generated code only in an isolated worker/environment: the Python runner and the ASP.NET verification pipeline use local subprocesses, not a security boundary.

## Compare on the same initially incorrect programs

```sh
# Offline wiring test, never include mock results in model comparisons:
python -m tivr.run_benchmark test_tasks.jsonl --mock --run-id smoke --runs-root /tmp/tivr-runs

# Live: configure TIVR_API_KEY and TIVR_MODEL in the runner environment first.
python -m tivr.run_benchmark /tmp/paper-tasks.jsonl --mode dou --feedback-regime dou --k 2 --sample-size 120 --seed 42 --run-id baseline
python -m tivr.run_benchmark /tmp/paper-tasks.jsonl --mode dou_no_bt --feedback-regime dou --k 2 --sample-size 120 --seed 42 --generation-cache runs/baseline/generation_cache.json --run-id without-taxonomy
```

Use new run IDs on subsequent runs. Keep the dataset, cache, model/version, decoding settings, seed, and feedback regime fixed. The manifest records the selected IDs **before** repair. The summary counts initially failing **programs** that reach PASS within the budget, carrying forward earlier successes; no eligible programs means no measurable RSR. `strict` is a separate visible-feedback experiment and needs visible tests; the prepared paper-task export supplies the hidden benchmark oracle for `dou`. A small cohort is a pilot. Do not report a mock run, a canonical smoke check, or a run with missing model evidence as model accuracy.

## Validate changes

```sh
npm ci && npm run typecheck && npm test && npm run build
python -m pip install -r requirements-dev.txt
python -m pytest -q
dotnet test VeriFlow.slnx  # .NET 10; prepare the integration fixtures first
```

The mounted UI uses `src/App.tsx` and `src/services/`. The separate `src/components/experiments`, session inspector and `src/api/endpoints.ts` are prototype interfaces, **not shipped server routes**. Run batch experiments with the CLI, not those prototype screens. This workflow does not reproduce expert annotation, RWPB, or a nine-model study by itself.

Provider keys are no longer synced to an account by email. If you used an older deployment, rotate previously stored provider keys and purge the legacy credential columns/backups according to your retention policy.

## Stronger candidate checks

The blocking benchmark profile runs on every generated candidate and every
repair candidate. It retains the locked syntax/import/test/runtime oracle and
adds (1) subprocess import resolution for candidate imports, including imports
inside functions, (2) blocking Semgrep `ERROR` rules tagged as overfitting, and
(3) a tracemalloc peak limit for the isolated pytest run. Missing Semgrep or a
missing resource measurement is recorded as an unverified blocking finding,
not a pass. Existing wall-clock enforcement still kills the pytest process tree
at the configured timeout. The default memory ceiling is 512 MiB for the whole
pytest process; it is configurable through `ProjectVerifier` when embedded.

mypy and radon remain advisory. General security Semgrep patterns are reported
as advisory; only the explicit overfitting category blocks. The rules are
heuristics, so the high-confidence evasion shapes are kept narrow and findings
are attached to the candidate report. Run the strict standalone profile with:

```sh
python -m tivr.verify_cli --project PATH --out report.json --strict-gates --advisory
```

Task-specific Hypothesis and metamorphic tests are generated only when a task
provides `verification` metadata. This avoids the unsound practice of treating
every type-annotated value as valid input. `scripts/prepare_benchmark_suites.py
--tasks-out ...` now attaches a trusted-reference differential spec to HumanEval+,
MBPP+, and APPS+ function tasks. APPS stdin/stdout tasks do not receive random
inputs without a problem-specific input grammar. The differential harness keeps
the reference in a private oracle subprocess and sends generated inputs (not
reference source or expected values) to a separate candidate worker. Each worker
has a deadline; the candidate worker also enforces the configured process-RSS
peak limit via stdlib `resource`. The whole pytest subprocess uses `tracemalloc`
for Python-allocation peaks. Both workers use a stable `PYTHONHASHSEED`, and candidate-side
serialization uses the repository's equivalence rules. Strategies are shaped
from observed task examples rather than type hints alone; inputs rejected by the
reference are filtered as invalid. It requires at least ten valid generated inputs beyond
forced benchmark examples; otherwise the layer is unverified and fails closed.

A minimal task-authored property configuration is:

```json
{"verification": {
  "pbt": {"function": "add", "valid_inputs": {"a": "int", "b": "int"},
          "properties": [{"kind": "commutative"}]},
  "metamorphic": [{"function": "sum_values", "kind": "sum_add_zero",
                    "arguments": {"values": "list_int"}}],
  "differential": {"function": "add", "reference_source": "...trusted source...",
                   "argument_examples": [[1, 2], [3, 4]], "atol": 0}
}}
```

Supported strategy/relation names and conservative limits are implemented in
`tivr/verify/pbt.py`, `tivr/verify/metamorphic.py`, and
`tivr/verify/differential.py`. Without task metadata, PBT/metamorphic properties
are not evaluated; they are **not** evidence of a pass. Docstring spec-gap
probes are generated only for supported, unambiguous `Raises ValueError if
<argument> is negative` and `returns None if <argument> is empty` statements,
and are included only after passing against the original and failing against a
targeted mutation.

## Calibration and evidence (2026-11-30)

Research influenced the design in three ways: EvalPlus uses seed inputs,
type-aware mutation, and differential checking, while warning that invalid inputs
can create false positives and that benchmark reference implementations can
also be wrong; property-based testing is useful for exploring and shrinking
counterexamples but is only as sound as its input strategy; and metamorphic
relations require domain knowledge rather than type guesses. Sources: Liu et al.,
[EvalPlus (NeurIPS 2023)](https://proceedings.neurips.cc/paper_files/paper/2023/file/43e9d647ccd3e4b7b5baab53f0368686-Paper-Conference.pdf),
[Hypothesis API documentation](https://hypothesis.readthedocs.io/en/latest/reference/api.html),
and Segura et al., [A Survey on Metamorphic Testing](https://www.isa.us.es/sites/default/files/segura16-tr.pdf).

Measured in the local `.venv` with prepared HumanEval+, MBPP+, and selected
APPS+ function-task metadata (715 tasks with differential specs):

| Dataset | Tasks | Canonical differential PASS | UNVERIFIED | FAIL |
|---|---:|---:|---:|---:|
| HumanEval+ | 164 | 163 (99.4%) | 1 (0.6%) | 0 |
| MBPP+ | 399 | 395 (99.0%) | 4 (1.0%) | 0 |
| APPS+ selected | 152 | 131 (86.2%) | 21 (13.8%) | 0 |
| **Total** | **715** | **689 (96.4%)** | **26 (3.6%)** | **0** |

The candidate in this calibration was each task's own canonical reference. The
baseline locked-suite smoke check passed **1,163/1,163** canonical programs. The
repository pytest suite passed **710 tests, with 1 skipped**. Six additional
end-to-end strict-profile checks (HumanEval/0, MBPP/2, APPS+ 5341, and three
APPS+ tasks previously flagged by the broad catch/default rule) all passed after
that low-confidence broad rule was removed. Of the 26
unverified differential cases, 7 have unsupported reference signatures, 1
exceeded the 2-second per-reference-call timeout, and the remainder could not
yield ten valid generated inputs or had an unsupported strategy. The differential
worker tests up to 100 generated cases (adaptively fewer for slow references),
with 45 seconds for the candidate and a 60-second total gate budget. Strict mode
blocks all UNVERIFIED outcomes; therefore the differential layer's measured
canonical acceptance ceiling is 96.4%, not 100%. In particular, selected APPS+
coverage is not yet calibrated well enough for broad strict acceptance. Do not
interpret the 689 passes as a verifier accuracy score or proof of correctness.

A targeted paired mutation check altered one canonical program per dataset:
HumanEval/0 returned `True` for singleton lists, MBPP/2 used set union instead
of intersection, and APPS+ 5341 omitted the final sliding window. The differential
gate caught **3/3** mutations; each corresponding canonical program passed. This
small, hand-selected experiment demonstrates those bug shapes only, not general
mutation score or LLM detection strength. No claim is made about model acceptance
rates or general verifier sensitivity.
