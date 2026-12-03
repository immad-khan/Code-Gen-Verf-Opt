import type { VerificationResponse, VerificationTechnique } from '../services/verificationService';

export interface VerificationScoreSummary {
  passed: number;
  evaluated: number;
  score: number | null;
}

export interface PassingRateSummary {
  passed: number | null;
  total: number | null;
  rate: number | null;
}

function isUnitTestTechnique(technique: Partial<VerificationTechnique>): boolean {
  if (technique.id === 3) return true;
  if (typeof technique.id === 'number' && technique.id > 0) return false;
  const name = (technique.name ?? '').toLowerCase();
  return name.includes('unit test') || name === 'pytest';
}

/**
 * Unit-test Passing Rate: exclusively measures locked pytest unit test items
 * (`passedTests / totalTests`), kept strictly separate from Verification Score.
 */
export function summarizePassingRate(
  response: VerificationResponse | null | undefined,
): PassingRateSummary {
  const m = response?.metrics;
  if (!m || !m.totalTests || m.totalTests <= 0) {
    return {
      passed: m?.passedTests ?? null,
      total: m?.totalTests ?? null,
      rate: null,
    };
  }
  return {
    passed: m.passedTests,
    total: m.totalTests,
    rate: Math.round(m.passRate),
  };
}

/**
 * Verification Score: scores ALL non-unit-test checks (AST/syntax, imports,
 * runtime trace, mypy, radon, semgrep, resource gate, and executed independent
 * prompt/fuzz/differential probes). Unit test passing is reported separately
 * as Passing Rate so the two metrics never double-count or mask each other.
 */
export function summarizeVerificationScore(
  response: VerificationResponse | null | undefined,
): VerificationScoreSummary {
  if (!response) return { passed: 0, evaluated: 0, score: null };

  let passed = 0;
  let evaluated = 0;

  for (const technique of response.techniques ?? []) {
    if (isUnitTestTechnique(technique)) continue;
    const status = (technique.status ?? '').toUpperCase();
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

  // WebVerificationChecks publishes the same Hypothesis fuzz run as technique 9.
  // Count that canonical technique once instead of counting its raw result again.
  const hasHypothesisTechnique = (response.techniques ?? []).some(technique => technique.id === 9);
  const fuzz = independent?.fuzzCheck;
  if (fuzz?.executed && !hasHypothesisTechnique) {
    evaluated += 1;
    if (
      !fuzz.hasUnexpectedException &&
      !fuzz.hasWrongReturnType &&
      !fuzz.hasTimeout &&
      !fuzz.timedOut &&
      !fuzz.harnessError
    ) {
      passed += 1;
    }
  }

  return {
    passed,
    evaluated,
    score: evaluated > 0 ? Math.round((passed / evaluated) * 100) : null,
  };
}
