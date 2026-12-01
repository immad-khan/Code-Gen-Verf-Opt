import { describe, expect, it } from 'vitest';
import type { OptimizationResponse } from '../types';
import { appendRepairIteration } from './repairIterations';

const diagnosis = (totalBugs: number, syntaxBugs = 0) => ({
  bugs: [], totalBugs, syntaxBugs, runtimeBugs: 0, functionalBugs: totalBugs - syntaxBugs, secondaryDistribution: {},
});

const response = (iterationNumber: number, before: number, after: number, verdict: string): OptimizationResponse => ({
  iterations: [{
    iterationNumber, diagnosis: diagnosis(before), critiquePrompt: `prompt ${iterationNumber}`,
    llmCritiqueResponse: `response ${iterationNumber}`, repairedFiles: [], reVerification: { overallVerdict: verdict },
    bugsFixedThisIteration: Math.max(0, before - after), bugsRemainingAfter: after, durationMs: 10,
  }],
  initialDiagnosis: diagnosis(before), finalDiagnosis: diagnosis(after),
  summary: {
    totalBugsBefore: before, totalBugsAfter: after, totalBugsFixed: Math.max(0, before - after),
    repairSuccessRate: verdict === 'VERIFIED' ? 100 : 0, iterationsPerformed: 1,
    bugsFixedIteration1: Math.max(0, before - after), bugsFixedIteration2: 0,
    syntaxRepairRate: null, runtimeRepairRate: null, functionalRepairRate: null,
    bugEvolutions: [], initialVerdict: 'FAIL', finalVerdict: verdict, initialPassRate: 0, finalPassRate: 50,
  },
  totalDurationMs: 10,
});

describe('appendRepairIteration', () => {
  it('preserves round zero and iteration one while appending iteration two with cumulative summary', () => {
    const first = response(1, 3, 2, 'FAIL');
    const next = response(1, 2, 0, 'VERIFIED');
    const merged = appendRepairIteration(first, next);

    expect(merged.iterations.map((iteration) => iteration.iterationNumber)).toEqual([1, 2]);
    expect(merged.initialDiagnosis.totalBugs).toBe(3);
    expect(merged.finalDiagnosis.totalBugs).toBe(0);
    expect(merged.summary).toMatchObject({
      totalBugsBefore: 3,
      totalBugsAfter: 0,
      totalBugsFixed: 3,
      bugsFixedIteration1: 1,
      bugsFixedIteration2: 2,
      initialPassRate: 0,
      finalPassRate: 50,
      repairSuccessRate: 100,
    });
  });

  it('does not invent an iteration if the backend skips repair because tests already pass', () => {
    const first = response(1, 2, 1, 'VERIFIED');
    const skipped = { ...response(1, 1, 1, 'VERIFIED'), iterations: [] };
    expect(appendRepairIteration(first, skipped)).toBe(first);
  });
});
