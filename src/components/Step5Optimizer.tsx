import React, { useEffect, useMemo, useState } from 'react';
import {
  ArrowLeft,
  CheckCircle2,
  Download,
  Lock,
  Play,
  RotateCcw,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
  Square,
  Zap,
} from 'lucide-react';
import type { GeneratedCodeFile, InterfaceDefinition, LockedTestSuite } from '../types';
import type { VerificationResponse } from '../services/verificationService';
import { summarizePassingRate, summarizeVerificationScore } from '../lib/verificationSummary';
import type { LogEntry, PipelineResult } from '../optimizer/engineTypes';
import { findPrimaryPythonFile } from '../optimizer/verificationIntegration';
import { CodeEditor } from '../optimizer/components/CodeEditor';
import { ProgressLog } from '../optimizer/components/ProgressLog';
import { Results, ResultsBoundary } from '../optimizer/components/Results';

export interface OptimizerWorkbenchState {
  status: 'idle' | 'checking' | 'running' | 'applied' | 'unchanged' | 'skipped' | 'rejected' | 'unavailable';
  message: string;
  result?: PipelineResult;
  log?: LogEntry[];
}

interface Step5OptimizerProps {
  files: GeneratedCodeFile[];
  preOptimizationFiles?: GeneratedCodeFile[] | null;
  confirmedInterface?: InterfaceDefinition | null;
  lockedTestSuite?: LockedTestSuite | null;
  prompt: string;
  backendVerification: VerificationResponse | null;
  optimizerState: OptimizerWorkbenchState;
  onRunOptimizer: (params: {
    targetFile: GeneratedCodeFile;
    code: string;
    stdin: string;
    hints: string;
  }) => void;
  onCancelOptimizer?: () => void;
  onRevertOptimization?: () => void;
  onGoToVerification: () => void;
  onGoToRepair: () => void;
  onExport: () => void;
}

function isEditablePythonCandidate(file: GeneratedCodeFile): boolean {
  const path = (file.path || file.name).replace(/\\/g, '/');
  const name = path.split('/').pop()?.toLowerCase() ?? '';
  return (
    (file.language ?? 'python').toLowerCase() === 'python' &&
    name.endsWith('.py') &&
    name !== 'conftest.py' &&
    !name.startsWith('test_') &&
    !name.endsWith('_test.py')
  );
}

export const Step5Optimizer: React.FC<Step5OptimizerProps> = ({
  files,
  preOptimizationFiles,
  confirmedInterface,
  lockedTestSuite,
  prompt,
  backendVerification,
  optimizerState,
  onRunOptimizer,
  onCancelOptimizer,
  onRevertOptimization,
  onGoToVerification,
  onGoToRepair,
  onExport,
}) => {
  const sourceFiles = preOptimizationFiles && preOptimizationFiles.length > 0 ? preOptimizationFiles : files;
  const candidateFiles = useMemo(() => {
    const filtered = sourceFiles.filter(isEditablePythonCandidate);
    return filtered.length > 0 ? filtered : files.filter(isEditablePythonCandidate);
  }, [sourceFiles, files]);

  const primaryDefault = useMemo(
    () => findPrimaryPythonFile(sourceFiles, confirmedInterface?.name) ?? candidateFiles[0],
    [sourceFiles, confirmedInterface?.name, candidateFiles],
  );

  const [selectedPath, setSelectedPath] = useState<string>(
    () => primaryDefault?.path || primaryDefault?.name || 'solution.py',
  );
  const selectedFile = useMemo(
    () =>
      candidateFiles.find(f => (f.path || f.name) === selectedPath) ??
      primaryDefault ??
      candidateFiles[0],
    [candidateFiles, selectedPath, primaryDefault],
  );

  const [codeDraft, setCodeDraft] = useState<string>(() => selectedFile?.content ?? '');
  const [stdinValue, setStdinValue] = useState<string>('');
  const [hintsValue, setHintsValue] = useState<string>(() => prompt);
  const [showAdvancedInputs, setShowAdvancedInputs] = useState<boolean>(
    () => Boolean(confirmedInterface?.isStdinStdout),
  );

  useEffect(() => {
    if (selectedFile) {
      setCodeDraft(selectedFile.content);
    }
  }, [selectedFile]);

  useEffect(() => {
    setHintsValue(prompt);
  }, [prompt]);

  useEffect(() => {
    if (confirmedInterface?.isStdinStdout || optimizerState.result?.stdin_hint) {
      setShowAdvancedInputs(true);
    }
  }, [confirmedInterface?.isStdinStdout, optimizerState.result?.stdin_hint]);

  const isRunning = optimizerState.status === 'running' || optimizerState.status === 'checking';
  const baselineVerified = backendVerification?.overallVerdict === 'VERIFIED';
  const passingSummary = summarizePassingRate(backendVerification);
  const verificationScore = summarizeVerificationScore(backendVerification);
  const hasAppliedRewrite = optimizerState.status === 'applied' && Boolean(preOptimizationFiles);

  const statusTone =
    optimizerState.status === 'applied'
      ? 'border-emerald-300 bg-emerald-50/80 text-emerald-950'
      : optimizerState.status === 'unchanged'
      ? 'border-slate-200 bg-slate-50 text-slate-800'
      : optimizerState.status === 'running' || optimizerState.status === 'checking'
      ? 'border-violet-300 bg-violet-50/70 text-violet-950'
      : 'border-amber-300 bg-amber-50/80 text-amber-950';

  const handleTriggerRun = () => {
    if (!selectedFile || isRunning || !codeDraft.trim()) return;
    onRunOptimizer({
      targetFile: selectedFile,
      code: codeDraft,
      stdin: stdinValue,
      hints: hintsValue,
    });
  };

  return (
    <div className="flex-1 max-w-[1400px] w-full mx-auto px-4 md:px-8 py-6 flex flex-col gap-6 animate-fade-up">
      {/* Header Bar */}
      <div className="flex flex-wrap items-center justify-between gap-4 pb-3 border-b border-[color:var(--color-hairline)]">
        <div>
          <div className="flex items-center gap-3 mb-1">
            <button
              onClick={onGoToVerification}
              className="inline-flex items-center gap-1.5 text-xs text-[color:var(--color-ink-muted)] hover:text-[color:var(--color-ink)] font-medium transition cursor-pointer"
            >
              <ArrowLeft className="w-3.5 h-3.5" /> Back to Verification
            </button>
            <span className="text-[color:var(--color-hairline)]">·</span>
            <button
              onClick={onGoToRepair}
              className="inline-flex items-center gap-1 text-xs text-[color:var(--color-ink-muted)] hover:text-[color:var(--color-ink)] font-medium transition cursor-pointer"
            >
              <Sparkles className="w-3 h-3" /> Step 6 (Repair)
            </button>
          </div>
          <div className="flex flex-wrap items-center gap-3">
            <h1 className="text-2xl font-bold text-[color:var(--color-ink)] tracking-tight">
              Verified Complexity &amp; Runtime Optimizer
            </h1>
            <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-[#7c3aed]/15 text-[color:var(--color-brand)] border border-[#7c3aed]/30">
              <Zap className="w-3 h-3" /> Step 7 · Neural Beam + 40-Rule AST Engine
            </span>
          </div>
          <p className="text-xs text-[color:var(--color-ink-muted)] mt-1">
            Zero-LLM deterministic AST &amp; algorithmic pass scheduling inside an isolated Pyodide WebAssembly worker, guarded by differential testing, A/A noise controls, and locked backend re-verification.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2.5">
          {hasAppliedRewrite && onRevertOptimization && (
            <button
              onClick={onRevertOptimization}
              disabled={isRunning}
              className="btn-ghost px-3.5 py-2 text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
            >
              <RotateCcw className="w-3.5 h-3.5" /> Revert to Pre-Optimized Code
            </button>
          )}
          <button
            onClick={onExport}
            className="btn-ghost px-3.5 py-2 text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
          >
            <Download className="w-3.5 h-3.5" /> Export Report
          </button>
          {isRunning && onCancelOptimizer ? (
            <button
              onClick={onCancelOptimizer}
              className="rounded-xl border border-rose-300 bg-rose-50 px-4 py-2 text-xs font-semibold text-rose-700 hover:bg-rose-100 transition flex items-center gap-1.5 cursor-pointer"
            >
              <Square className="w-3.5 h-3.5" /> Cancel Run
            </button>
          ) : (
            <button
              onClick={handleTriggerRun}
              disabled={!selectedFile || !codeDraft.trim() || !baselineVerified}
              title={
                !baselineVerified
                  ? 'Baseline must pass locked verification (VERIFIED) before optimization runs.'
                  : 'Run verified AST & algorithmic optimization'
              }
              className="btn-primary px-4 py-2 text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
            >
              <Play className="w-3.5 h-3.5" />
              {optimizerState.result ? 'Re-Run Verified Optimizer' : 'Run Verified Optimizer'}
            </button>
          )}
        </div>
      </div>

      {/* Three-Gate Safety Contract Banner */}
      <div className="grid gap-3 md:grid-cols-3">
        {/* Gate 1: Baseline Correctness */}
        <div className="veriflow-card rounded-2xl p-3.5 flex items-start gap-3">
          {baselineVerified ? (
            <ShieldCheck className="w-5 h-5 text-emerald-600 shrink-0 mt-0.5" />
          ) : (
            <ShieldAlert className="w-5 h-5 text-amber-600 shrink-0 mt-0.5" />
          )}
          <div className="min-w-0 text-xs">
            <div className="font-bold text-slate-900">Gate 1 · Locked Baseline Correctness</div>
            <div className="mt-0.5 text-[11px] text-slate-600">
              Verdict:{' '}
              <span
                className={`font-mono font-semibold ${
                  baselineVerified ? 'text-emerald-700' : 'text-amber-700'
                }`}
              >
                {backendVerification?.overallVerdict || 'NOT_RUN'}
              </span>
              {lockedTestSuite?.hash && (
                <span className="ml-2 inline-flex items-center gap-1 font-mono text-[10px] text-slate-500">
                  <Lock className="w-2.5 h-2.5" /> {lockedTestSuite.hash.slice(0, 10)}…
                </span>
              )}
              {backendVerification && (
                <div className="mt-0.5 text-[10.5px] text-slate-500">
                  Passing Rate: <span className="font-mono font-semibold text-slate-700">{passingSummary.rate != null ? `${passingSummary.rate}%` : '—'}</span>
                  {' · '}
                  Verification Score: <span className="font-mono font-semibold text-slate-700">{verificationScore.score != null ? `${verificationScore.score}%` : '—'}</span>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Gate 2: Differential & Benchmark Control */}
        <div className="veriflow-card rounded-2xl p-3.5 flex items-start gap-3">
          <Zap className="w-5 h-5 text-violet-600 shrink-0 mt-0.5" />
          <div className="min-w-0 text-xs">
            <div className="font-bold text-slate-900">Gate 2 · Differential &amp; A/B Speedup</div>
            <div className="mt-0.5 text-[11px] text-slate-600">
              {optimizerState.result?.protocol ? (
                <>
                  Final diff:{' '}
                  <span
                    className={`font-mono font-semibold ${
                      optimizerState.result.protocol.final_verification_ok
                        ? 'text-emerald-700'
                        : 'text-rose-700'
                    }`}
                  >
                    {optimizerState.result.protocol.final_verification_ok ? 'PASS' : 'REVERTED'}
                  </span>{' '}
                  · A/A control:{' '}
                  <span
                    className={`font-mono font-semibold ${
                      optimizerState.result.protocol.benchmark_trustworthy
                        ? 'text-emerald-700'
                        : 'text-slate-600'
                    }`}
                  >
                    {optimizerState.result.protocol.benchmark_trustworthy == null
                      ? 'n/a'
                      : optimizerState.result.protocol.benchmark_trustworthy
                      ? 'TRUSTWORTHY'
                      : 'NOISY'}
                  </span>
                </>
              ) : (
                'Requires ≥100 differential checks + trustworthy speedup over A/A noise.'
              )}
            </div>
          </div>
        </div>

        {/* Gate 3: Post-Optimization Locked Re-Verification */}
        <div className="veriflow-card rounded-2xl p-3.5 flex items-start gap-3">
          <CheckCircle2
            className={`w-5 h-5 shrink-0 mt-0.5 ${
              optimizerState.status === 'applied' ? 'text-emerald-600' : 'text-slate-400'
            }`}
          />
          <div className="min-w-0 text-xs">
            <div className="font-bold text-slate-900">Gate 3 · Locked Post-Check Guard</div>
            <div className="mt-0.5 text-[11px] text-slate-600">
              {optimizerState.status === 'applied' ? (
                <span className="text-emerald-700 font-medium">
                  Promoted — optimized code passed locked backend verification.
                </span>
              ) : optimizerState.status === 'unchanged' ? (
                'Original verified code retained (no faster rewrite claimed).'
              ) : optimizerState.status === 'rejected' ? (
                <span className="text-amber-700 font-medium">
                  Candidate rejected — original verified code retained.
                </span>
              ) : (
                'Optimized candidates replace baseline only if locked suite stays VERIFIED.'
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Status Notice / Unverified Baseline Guard */}
      {!baselineVerified ? (
        <div className="rounded-2xl border border-amber-300 bg-amber-50 p-4 text-xs text-amber-950 flex flex-wrap items-center justify-between gap-3">
          <div>
            <div className="font-bold text-sm">
              Baseline is {backendVerification?.overallVerdict || 'not verified yet'} — repair correctness before optimizing
            </div>
            <p className="mt-1 text-amber-900/90 leading-relaxed">
              In VeriFlow&apos;s methodology, performance optimization only runs on functionally verified programs so algorithmic rewrites never mask failing tests. Fix the program in Step 6 (Repair) or verify it in Step 5 first; once repaired to <span className="font-mono font-semibold">VERIFIED</span>, it flows directly here.
            </p>
          </div>
          <div className="flex items-center gap-2 shrink-0">
            <button
              onClick={onGoToVerification}
              className="rounded-xl border border-amber-400 bg-white px-3.5 py-2 font-semibold text-amber-900 hover:bg-amber-100 transition cursor-pointer"
            >
              Step 5 · Verify
            </button>
            <button
              onClick={onGoToRepair}
              className="btn-primary px-4 py-2 font-semibold flex items-center gap-1.5 cursor-pointer"
            >
              <Sparkles className="w-3.5 h-3.5" /> Step 6 · Repair Code →
            </button>
          </div>
        </div>
      ) : (
        optimizerState.status !== 'idle' && (
          <div className={`rounded-2xl border px-4 py-3 text-xs ${statusTone}`} role="status">
            <span className="font-bold uppercase tracking-wider text-[10.5px] mr-2">
              Optimizer · {optimizerState.status}
            </span>
            <span>{optimizerState.message}</span>
          </div>
        )
      )}

      {/* Main Two-Column Optimizer Workbench */}
      <div className="grid gap-6 lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)]">
        {/* Left: Baseline Source, Stdin/Hints & Engine Trace */}
        <section className="space-y-4 lg:self-start min-w-0">
          <div className="veriflow-card space-y-3.5 rounded-2xl p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex items-center gap-2">
                <h2 className="text-sm font-bold text-slate-900">
                  {hasAppliedRewrite ? 'Pre-Optimization Baseline Source' : 'Target Python Source'}
                </h2>
                {candidateFiles.length > 1 && (
                  <select
                    aria-label="Target Python file"
                    value={selectedFile?.path || selectedFile?.name || ''}
                    onChange={e => setSelectedPath(e.target.value)}
                    className="rounded-lg border border-slate-200 bg-white px-2.5 py-1 font-mono text-xs text-slate-700"
                  >
                    {candidateFiles.map(file => {
                      const key = file.path || file.name;
                      return (
                        <option key={key} value={key}>
                          {key}
                        </option>
                      );
                    })}
                  </select>
                )}
              </div>
              <button
                type="button"
                onClick={() => setShowAdvancedInputs(v => !v)}
                className="rounded-lg border border-slate-200 bg-white px-2.5 py-1 text-[11px] font-medium text-slate-600 hover:border-slate-300 hover:text-slate-900 cursor-pointer"
              >
                {showAdvancedInputs ? 'Hide Stdin / Hints' : 'Stdin / Shape Hints'}
              </button>
            </div>

            <CodeEditor
              value={codeDraft}
              onChange={setCodeDraft}
              onRun={() => baselineVerified && !isRunning && handleTriggerRun()}
              filename={selectedFile?.path || selectedFile?.name || 'solution.py'}
              placeholder="# Verified Python source appears here."
              minHeight={320}
            />

            {showAdvancedInputs && (
              <div className="grid gap-3 pt-1 sm:grid-cols-2">
                <div>
                  <label className="block text-[11px] font-semibold text-slate-600 mb-1">
                    Program Stdin (for stdin/stdout scripts)
                  </label>
                  <textarea
                    value={stdinValue}
                    onChange={e => setStdinValue(e.target.value)}
                    rows={3}
                    placeholder="Optional sample stdin (e.g. 5&#10;1 -2 3 4 -1)"
                    className="w-full rounded-xl border border-slate-200 bg-slate-50/70 px-3 py-2 font-mono text-xs text-slate-800 focus:bg-white"
                  />
                </div>
                <div>
                  <label className="block text-[11px] font-semibold text-slate-600 mb-1">
                    Input Shape / Constraint Hints
                  </label>
                  <textarea
                    value={hintsValue}
                    onChange={e => setHintsValue(e.target.value)}
                    rows={3}
                    placeholder="Task constraints or input hints used to guide worst-case input synthesis"
                    className="w-full rounded-xl border border-slate-200 bg-slate-50/70 px-3 py-2 font-mono text-xs text-slate-800 focus:bg-white"
                  />
                </div>
              </div>
            )}

            <div className="flex flex-wrap items-center justify-between gap-2 pt-1 text-[11px] text-slate-400">
              <span>Ctrl/Cmd + Enter to run in isolated Pyodide WASM worker</span>
              {hasAppliedRewrite && (
                <span className="font-semibold text-emerald-700">
                  Active Step 4/5 code has been updated to the optimized version
                </span>
              )}
            </div>
          </div>

          <ProgressLog log={optimizerState.log ?? []} running={isRunning} />
        </section>

        {/* Right: Rich Optimization Results (DAG, Speedup Bar Chart, Log-Log Growth, Rules, Diff) */}
        <section className="min-w-0">
          {optimizerState.result && optimizerState.result.ok ? (
            <ResultsBoundary resetKey={optimizerState.result.original?.code ?? codeDraft}>
              <Results r={optimizerState.result} />
            </ResultsBoundary>
          ) : isRunning ? (
            <div className="veriflow-card flex h-[420px] flex-col items-center justify-center gap-3 rounded-2xl p-8 text-center">
              <div className="h-8 w-8 animate-spin rounded-full border-2 border-violet-100 border-t-[#7C3AED]" />
              <div className="text-sm font-semibold text-slate-800">
                Analyzing AST complexity, scheduling passes &amp; benchmarking…
              </div>
              <div className="max-w-md font-mono text-xs text-slate-500">
                {optimizerState.message}
              </div>
            </div>
          ) : (
            <div className="veriflow-card flex h-[420px] flex-col items-center justify-center rounded-2xl p-8 text-center">
              <Zap className="w-8 h-8 text-violet-500 mb-2" />
              <div className="text-sm font-semibold text-slate-800">
                {baselineVerified
                  ? 'Ready to analyze & optimize verified Python code'
                  : 'Waiting for a VERIFIED program baseline'}
              </div>
              <p className="mt-1.5 max-w-md text-xs leading-relaxed text-slate-500">
                {baselineVerified
                  ? 'Click "Run Verified Optimizer" to execute neural-guided AST pass scheduling, randomized differential verification, empirical Big-O growth fitting, and locked pytest re-verification.'
                  : 'Complete verification (Step 5) or repair failing tests (Step 6) first. Repaired programs automatically enter this optimizer when applied.'}
              </p>
            </div>
          )}
        </section>
      </div>
    </div>
  );
};
