import type { VerificationResponse } from '../services/verificationService';

export interface VerificationScoreSummary {
  passed: number;
  evaluated: number;
  score: number | null;
}

/** Summarize completed pipeline techniques only; advisory checks are not mixed in. */
export function summarizeVerificationScore(
  response: VerificationResponse | null | undefined,
): VerificationScoreSummary {
  if (!response) return { passed: 0, evaluated: 0, score: null };

  const evaluated = (response.techniques ?? []).filter((technique) =>
    ['PASS', 'FAIL', 'SKIP', 'ERROR'].includes(technique.status.toUpperCase()),
  );
  const passed = evaluated.filter((technique) => technique.status.toUpperCase() === 'PASS').length;

  return {
    passed,
    evaluated: evaluated.length,
    score: evaluated.length > 0 ? Math.round((passed / evaluated.length) * 100) : null,
  };
}
