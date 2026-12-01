import { describe, expect, it } from 'vitest';
import type { VerificationResponse } from '../services/verificationService';
import { summarizeVerificationScore } from './verificationSummary';

function response(value: Partial<VerificationResponse>): VerificationResponse {
  return value as VerificationResponse;
}

describe('summarizeVerificationScore', () => {
  it('does not confuse a 100% pytest rate with an overall passing verification', () => {
    const score = summarizeVerificationScore(response({
      techniques: [
        { status: 'PASS' },
        { status: 'PASS' },
        { status: 'FAIL' },
        { status: 'SKIP' },
      ] as VerificationResponse['techniques'],
      independentChecks: {
        promptExamples: { executed: false, totalExamples: 0, passedExamples: 0, failedExamples: 0, examples: [], warnings: [] },
        fuzzCheck: { executed: true, inputsTried: 50, hasUnexpectedException: true, hasWrongReturnType: false, hasTimeout: false, warnings: ['unexpected ValueError'] },
        secondSolution: { enabled: false, executed: false, totalInputsTested: 0, disagreementCount: 0, disagreements: [], warnings: [] },
        allWarnings: ['unexpected ValueError'],
      },
    }));

    expect(score).toEqual({ passed: 2, evaluated: 5, score: 40 });
  });

  it('includes executed prompt examples once, without double-counting allWarnings', () => {
    const score = summarizeVerificationScore(response({
      techniques: [{ status: 'PASS' }] as VerificationResponse['techniques'],
      independentChecks: {
        promptExamples: { executed: true, totalExamples: 2, passedExamples: 1, failedExamples: 1, examples: [], warnings: ['mismatch'] },
        fuzzCheck: { executed: false, inputsTried: 0, hasUnexpectedException: false, hasWrongReturnType: false, hasTimeout: false, warnings: [] },
        secondSolution: { enabled: false, executed: false, totalInputsTested: 0, disagreementCount: 0, disagreements: [], warnings: [] },
        allWarnings: ['mismatch'],
      },
    }));

    expect(score).toEqual({ passed: 1, evaluated: 2, score: 50 });
  });

  it('returns no score when no checks have run', () => {
    expect(summarizeVerificationScore(null)).toEqual({ passed: 0, evaluated: 0, score: null });
    expect(summarizeVerificationScore(response({ techniques: [] }))).toEqual({ passed: 0, evaluated: 0, score: null });
  });
});
