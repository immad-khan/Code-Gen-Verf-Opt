import type { VerificationResponse } from '../services/verificationService';

export interface VerificationScoreSummary {
  passed: number;
  evaluated: number;
  score: number | null;
}

/**
 * Overall diagnostic score across completed backend checks and executed
 * independent checks. This is intentionally distinct from the pytest-only
 * pass rate: failures, skipped checks, and fuzz anomalies cannot display 100%.
 */
export function summarizeVerificationScore(
  response: VerificationResponse | null | undefined,
): VerificationScoreSummary {
  if (!response) return { passed: 0, evaluated: 0, score: null };

  let passed = 0;
  let evaluated = 0;
  for (const technique of response.techniques ?? []) {
    const status = technique.status.toUpperCase();
    if (!['PASS', 'FAIL', 'SKIP', 'ERROR'].includes(status)) continue;
    evaluated += 1;
    if (status === 'PASS') passed += 1;
  }

  const independent = response.independentChecks;
  const prompt = independent?.promptExamples;
  if (prompt?.executed && prompt.totalExamples > 0) {
    evaluated += 1;
    if (prompt.failedExamples === 0) passed += 1;
  }

  const fuzz = independent?.fuzzCheck;
  if (fuzz?.executed) {
    evaluated += 1;
    if (!fuzz.hasUnexpectedException && !fuzz.hasWrongReturnType && !fuzz.hasTimeout) passed += 1;
  }

  const second = independent?.secondSolution;
  if (second?.enabled && second.executed) {
    evaluated += 1;
    if (second.disagreementCount === 0 && second.warnings.length === 0) passed += 1;
  }

  return {
    passed,
    evaluated,
    score: evaluated > 0 ? Math.round((passed / evaluated) * 100) : null,
  };
}
