import { describe, expect, it } from 'vitest';
import type { VerificationResponse } from '../services/verificationService';
import { summarizePassingRate, summarizeVerificationScore } from './verificationSummary';

function response(value: Partial<VerificationResponse>): VerificationResponse {
  return value as VerificationResponse;
}

describe('summarizePassingRate & summarizeVerificationScore', () => {
  it('separates unit-test Passing Rate from Verification Score for all other checks', () => {
    const sample = response({
      metrics: {
        passRate: 100,
        totalTests: 6,
        passedTests: 6,
      } as VerificationResponse['metrics'],
      techniques: [
        { id: 1, name: 'Syntax / AST Parsing', status: 'PASS' },
        { id: 2, name: 'Import / API Hallucination Detection', status: 'PASS' },
        { id: 3, name: 'Unit Test Execution (pytest)', status: 'PASS' },
        { id: 4, name: 'Runtime Error Detection', status: 'PASS' },
        { id: 5, name: 'Type Checking (mypy)', status: 'FAIL' },
        { id: 6, name: 'Radon Complexity & Maintainability', status: 'PASS' },
        { id: 7, name: 'Semgrep Security Scan', status: 'SKIP' },
        { id: 8, name: 'Pytest Resource Measurement', status: 'PASS' },
      ] as VerificationResponse['techniques'],
      independentChecks: {
        promptExamples: { executed: true, totalExamples: 2, passedExamples: 2, failedExamples: 0, examples: [], warnings: [] },
        fuzzCheck: {
          executed: true,
          inputsTried: 50,
          successfulCalls: 49,
          hasUnexpectedException: true,
          expectedRejections: 0,
          expectedExceptionCount: 0,
          expectedExceptions: [],
          unexpectedExceptionCount: 1,
          unexpectedExceptions: ['ZeroDivisionError'],
          hasWrongReturnType: false,
          wrongReturnTypeCount: 0,
          returnTypeChecked: true,
          expectedReturnType: 'int',
          observedReturnTypes: ['int'],
          slowCallCount: 0,
          durationThresholdMs: 1000,
          inputTypeSource: 'declared annotations',
          maxDurationMs: 10,
          hasTimeout: false,
          timedOut: false,
          harnessError: null,
          warnings: ['unexpected ZeroDivisionError'],
        },
        allWarnings: ['unexpected ZeroDivisionError'],
      },
    });

    // Unit test passing is exclusively Passing Rate (6/6 = 100%)
    expect(summarizePassingRate(sample)).toEqual({ passed: 6, total: 6, rate: 100 });

    // All other 9 checks (7 non-pytest pipeline checks + promptExamples + fuzzCheck):
    // PASS: id 1, 2, 4, 6, 8 + promptExamples = 6 passed out of 9 evaluated = 67%
    expect(summarizeVerificationScore(sample)).toEqual({ passed: 6, evaluated: 9, score: 67 });
  });

  it('returns null rate and score when no checks or tests have run', () => {
    expect(summarizePassingRate(null)).toEqual({ passed: null, total: null, rate: null });
    expect(summarizeVerificationScore(null)).toEqual({ passed: 0, evaluated: 0, score: null });
    expect(summarizeVerificationScore(response({ techniques: [] }))).toEqual({ passed: 0, evaluated: 0, score: null });
  });
});
