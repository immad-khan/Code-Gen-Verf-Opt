import { describe, expect, it } from 'vitest';
import type { VerificationResponse } from '../services/verificationService';
import { summarizeVerificationScore } from './verificationSummary';

function response(value: Partial<VerificationResponse>): VerificationResponse {
  return value as VerificationResponse;
}

describe('summarizeVerificationScore', () => {
  it('counts only pipeline techniques and does not mix in advisory samples', () => {
    const score = summarizeVerificationScore(response({
      techniques: [
        { status: 'PASS' },
        { status: 'PASS' },
        { status: 'FAIL' },
        { status: 'SKIP' },
      ] as VerificationResponse['techniques'],
      independentChecks: {
        promptExamples: { executed: true, totalExamples: 2, passedExamples: 2, failedExamples: 0, examples: [], warnings: [] },
        fuzzCheck: { executed: true, inputsTried: 50, successfulCalls: 50, hasUnexpectedException: false, expectedRejections: 0, expectedExceptionCount: 0, expectedExceptions: [], unexpectedExceptionCount: 0, unexpectedExceptions: [], hasWrongReturnType: false, wrongReturnTypeCount: 0, returnTypeChecked: true, expectedReturnType: 'int', observedReturnTypes: ['int'], slowCallCount: 0, durationThresholdMs: 1000, inputTypeSource: 'declared annotations', maxDurationMs: 10, hasTimeout: false, timedOut: false, harnessError: null, warnings: [] },
        allWarnings: [],
      },
    }));

    expect(score).toEqual({ passed: 2, evaluated: 4, score: 50 });
  });

  it('returns no score when no checks have run', () => {
    expect(summarizeVerificationScore(null)).toEqual({ passed: 0, evaluated: 0, score: null });
    expect(summarizeVerificationScore(response({ techniques: [] }))).toEqual({ passed: 0, evaluated: 0, score: null });
  });
});
