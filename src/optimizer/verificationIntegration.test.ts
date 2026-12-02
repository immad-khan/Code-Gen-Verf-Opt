import { describe, expect, it } from 'vitest';
import type { GeneratedCodeFile } from '../types';
import type { PipelineResult } from './engineTypes';
import {
  findPrimaryPythonFile,
  hasVerifiedPerformanceImprovement,
  isEligibleForAutomaticOptimization,
  replaceOptimizedFile,
} from './verificationIntegration';

const files: GeneratedCodeFile[] = [
  { name: 'test_solution.py', path: 'test_solution.py', language: 'python', content: 'def test_x(): pass', description: '', category: 'test' },
  { name: 'helpers.py', path: 'pkg/helpers.py', language: 'python', content: 'def helper(): pass', description: '', category: 'other' },
  { name: 'solution.py', path: 'solution.py', language: 'python', content: 'def solve(x):\n    return x', description: '', category: 'other' },
];

const successfulOptimizerResult = {
  ok: true,
  changed: true,
  identical: false,
  protocol: { final_verification_ok: true, benchmark_trustworthy: true },
  per_function: [{ name: 'solve', ratio: 1.3, claimed: true }],
} as PipelineResult;

describe('optimizer integration policy', () => {
  it('only optimizes after a fully verified baseline', () => {
    expect(isEligibleForAutomaticOptimization('VERIFIED')).toBe(true);
    expect(isEligibleForAutomaticOptimization('NOT_VERIFIED')).toBe(false);
    expect(isEligibleForAutomaticOptimization('FAIL')).toBe(false);
  });

  it('selects the file that defines the requested entry point and skips test modules', () => {
    expect(findPrimaryPythonFile(files, 'solve')?.path).toBe('solution.py');
    expect(findPrimaryPythonFile(files, 'missing')?.path).toBe('pkg/helpers.py');
  });

  it('requires final equivalence verification and a trusted measured speedup', () => {
    expect(hasVerifiedPerformanceImprovement(successfulOptimizerResult)).toBe(true);
    expect(hasVerifiedPerformanceImprovement({
      ...successfulOptimizerResult,
      protocol: { final_verification_ok: false, benchmark_trustworthy: true },
    } as PipelineResult)).toBe(false);
    expect(hasVerifiedPerformanceImprovement({
      ...successfulOptimizerResult,
      protocol: { final_verification_ok: true, benchmark_trustworthy: false },
    } as PipelineResult)).toBe(false);
  });

  it('replaces only the optimized candidate file', () => {
    const updated = replaceOptimizedFile(files, files[2], 'def solve(x): return x * 1');
    expect(updated[0]).toBe(files[0]);
    expect(updated[1]).toBe(files[1]);
    expect(updated[2].content).toContain('x * 1');
  });
});
