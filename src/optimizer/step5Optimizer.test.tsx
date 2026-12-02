import { renderToStaticMarkup } from 'react-dom/server';
import { describe, expect, it } from 'vitest';
import { Step5Optimizer } from '../components/Step5Optimizer';
import { Step3Verification } from '../components/Step3Verification';
import { PipelineNav } from '../components/PipelineNav';
import { createInitialResultData } from '../App';
import type { GeneratedCodeFile } from '../types';
import type { VerificationResponse } from '../services/verificationService';
import type { PerFunction, PipelineResult } from './engineTypes';

const noop = () => {};

const sampleFile: GeneratedCodeFile = {
  name: 'solution.py',
  path: 'solution.py',
  language: 'python',
  content: 'def max_subarray(nums):\n    return max(nums)\n',
  description: 'Solution module',
  category: 'solution',
};

const makeVerdict = (overallVerdict: string): VerificationResponse => ({
  overallVerdict,
  techniques: [],
  totalPassed: overallVerdict === 'VERIFIED' ? 5 : 0,
  totalFailed: overallVerdict === 'VERIFIED' ? 0 : 1,
  totalSkipped: 0,
  totalDurationMs: 120,
  metrics: {
    passRate: overallVerdict === 'VERIFIED' ? 100 : 0,
    totalTests: 5,
    passedTests: overallVerdict === 'VERIFIED' ? 5 : 0,
    failedTests: overallVerdict === 'VERIFIED' ? 0 : 5,
    skippedTests: 0,
    errorTests: 0,
    deselectedTests: 0,
    pytestDurationMs: 80,
    totalLinesOfCode: 10,
    avgCyclomaticComplexity: 2,
    maxCyclomaticComplexity: 2,
    totalApiCount: 1,
    commentCodeRatio: 0,
    maintainabilityIndex: 85,
    radonComplexFunctionCount: 0,
    semgrepFindingCount: 0,
    syntaxBugCount: 0,
    runtimeBugCount: 0,
    functionalBugCount: overallVerdict === 'VERIFIED' ? 0 : 1,
  },
});

const bestFn: PerFunction = {
  name: 'max_subarray',
  n: 400,
  orig_ms: 12.4,
  opt_ms: 0.4,
  ratio: 31.0,
  spread: 1.5,
  aa: 1.2,
  verdict: '31.00× faster',
  claimed: true,
};

const samplePipelineResult: PipelineResult = {
  ok: true,
  changed: true,
  identical: false,
  output_match: true,
  target_function: 'max_subarray',
  param_types: ['list[int]'],
  optimizer_notes: [],
  elapsed_ms: 245,
  original: {
    code: 'def max_subarray(nums):\n    best = nums[0]\n    return best\n',
    static: {
      functions: [
        {
          name: 'max_subarray',
          time: 'O(n²)',
          rank: 4,
          space: 'O(1)',
          params: ['nums'],
          notes: [],
          line: 1,
        },
      ],
      overall: 'O(n²)',
      overall_rank: 4,
      overall_space: 'O(1)',
      top_level: 'O(1)',
      notes: [],
    },
    run: { ok: true, error: null, stdout: '', times_ms: [12.4], best_ms: 12.4, median_ms: 12.4 },
  },
  optimized: {
    code: 'def max_subarray(nums):\n    return sum(nums)\n',
    static: {
      functions: [
        {
          name: 'max_subarray',
          time: 'O(n)',
          rank: 2,
          space: 'O(1)',
          params: ['nums'],
          notes: [],
          line: 1,
        },
      ],
      overall: 'O(n)',
      overall_rank: 2,
      overall_space: 'O(1)',
      top_level: 'O(1)',
      notes: [],
    },
    run: { ok: true, error: null, stdout: '', times_ms: [0.4], best_ms: 0.4, median_ms: 0.4 },
  },
  changes: [
    {
      title: 'Kadane linear-scan subarray rewrite',
      detail: 'Rewrites nested subarray accumulator into single-pass Kadane recurrence.',
      function: 'max_subarray',
      before: 'O(n²)',
      after: 'O(n)',
      kind: 'complexity',
      status: 'applied',
      message: 'Verified on 18 differential inputs',
      rule: 'kadane_subarray',
      verification: { method: 'differential', inputs: 18, valid: 18, exception_parity: 0 },
      ab: { ratio: 31.0, noise: 1.2, n: 400 },
      neural: { pred_ratio: 29.4, win_prob: 0.99, beam_score: 4.8 },
    },
  ],
  verification: {
    applied: 1,
    reverted: 0,
    suggested: 0,
    normal_runs_min: 18,
    normal_runs_total: 18,
    both_raised_total: 0,
    items: [],
  },
  per_function: [bestFn],
  protocol: {
    functions_changed: 1,
    functions_skipped: 0,
    measured_count: 1,
    function_total: 1,
    best_function: bestFn,
    control_pct: 1.2,
    benchmark_trustworthy: true,
    trust_reason: 'A/A drift 1.2% <= 5.0%',
    normal_runs_min: 18,
    normal_runs_total: 18,
    both_raised_total: 0,
    converged: true,
    final_verification_ok: true,
    final_verification_functions: ['max_subarray'],
    consistency: { max_subarray: 'consistent' },
    has_run_error: false,
  },
  neural_model: {
    architecture: 'Residual-GELU-MLP [34 -> 64 -> 64 -> 2]',
    parameters: 6434,
    feature_dim: 34,
    beam_width: 4,
    candidates_scored: 2,
    states_explored: 2,
    branch_splits: 0,
    held_out_r2: 0.9724,
    held_out_spearman: 0.9635,
    held_out_ranking_acc: 0.958,
    held_out_auroc: 0.9951,
  },
};

describe('Step 7 Verified Performance Optimizer UI', () => {
  it('renders Step 7 Optimize in PipelineNav', () => {
    const markup = renderToStaticMarkup(
      <PipelineNav currentStep={7} maxUnlockedStep={7} hasResult={true} onSelectStep={noop} />,
    );
    expect(markup).toContain('Optimize');
    expect(markup).toContain('AST + Neural speedup');
  });

  it('blocks optimization and links to Step 6 Repair when baseline is FAILED', () => {
    const markup = renderToStaticMarkup(
      <Step5Optimizer
        files={[sampleFile]}
        preOptimizationFiles={null}
        confirmedInterface={null}
        lockedTestSuite={null}
        prompt="Find maximum subarray sum"
        backendVerification={makeVerdict('FAILED')}
        optimizerState={{ status: 'skipped', message: 'Baseline failed.', log: [] }}
        onRunOptimizer={noop}
        onCancelOptimizer={noop}
        onRevertOptimization={noop}
        onGoToVerification={noop}
        onGoToRepair={noop}
        onExport={noop}
      />,
    );
    expect(markup).toContain('Baseline is FAILED — repair correctness before optimizing');
    expect(markup).toContain('Step 6 · Repair Code');
  });

  it('renders full Results dashboard and Revert button when verified speedup is applied', () => {
    const markup = renderToStaticMarkup(
      <Step5Optimizer
        files={[sampleFile]}
        preOptimizationFiles={[sampleFile]}
        confirmedInterface={null}
        lockedTestSuite={null}
        prompt="Find maximum subarray sum"
        backendVerification={makeVerdict('VERIFIED')}
        optimizerState={{
          status: 'applied',
          message: 'Applied 1 optimizer rewrite(s); locked verification still passes.',
          result: samplePipelineResult,
          log: [],
        }}
        onRunOptimizer={noop}
        onCancelOptimizer={noop}
        onRevertOptimization={noop}
        onGoToVerification={noop}
        onGoToRepair={noop}
        onExport={noop}
      />,
    );
    expect(markup).toContain('Revert to Pre-Optimized Code');
    expect(markup).toContain('O(n²)');
    expect(markup).toContain('O(n)');
    expect(markup).toContain('Kadane linear-scan subarray rewrite');
    expect(markup).toContain('31.00×');
  });

  it('renders unit test passing as Passing Rate and all other checks as Verification Score in Step 5', () => {
    const verif: VerificationResponse = {
      ...makeVerdict('VERIFIED'),
      techniques: [
        { id: 1, name: 'Syntax / AST Parsing', status: 'PASS', details: '', issues: [], durationMs: 5 },
        { id: 2, name: 'Import / API Hallucination Detection', status: 'PASS', details: '', issues: [], durationMs: 5 },
        { id: 3, name: 'Unit Test Execution (pytest)', status: 'PASS', details: '', issues: [], durationMs: 50 },
        { id: 4, name: 'Runtime Error Detection', status: 'PASS', details: '', issues: [], durationMs: 5 },
        { id: 5, name: 'Type Checking (mypy)', status: 'FAIL', details: '1 issue', issues: [], durationMs: 12 },
      ],
    };
    const markup = renderToStaticMarkup(
      <Step3Verification
        result={{
          ...createInitialResultData(),
          prompt: 'Test prompt',
          generatedCode: [sampleFile],
        }}
        onUpdateFindings={noop}
        onBackToCode={noop}
        onBackToPrompt={noop}
        onExport={noop}
        backendVerification={verif}
        isVerifying={false}
      />,
    );
    expect(markup).toContain('Verification Score');
    expect(markup).toContain('75%');
    expect(markup).toContain('3/4 checks passed');
    expect(markup).toContain('Passing Rate');
    expect(markup).toContain('100%');
    expect(markup).toContain('5/5 unit tests passed');
  });
});
